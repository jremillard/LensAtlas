"""US8351130B2/embodiment-4: zoom lens, 10 elements, 4.81 to 21.57 mm, f/2.07 to 3.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17, d19, d21
    1: (4.81, 2.07, 35.95, 0.7, 34.03, 17.38, 5.52, 0.87, 6.94),
    2: (10.55, 2.98, 20.17, 9.02, 19.23, 8.75, 2.68, 10.19, 11.87),
    3: (99.99, 6.0, 2.22, 60.25, 1.49, 2.12, 18.94, 17.27, 5.68),
    4: (5.97, 2.37, 32.98, 0.65, 30.05, 13.34, 4.59, 3.96, 7.63),
    5: (21.57, 3.4, 10.19, 29.84, 7.68, 10.16, 4.5, 15.43, 13.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-9.59704, 1.35033e-07, -8.96886e-10, 3.50282e-12),
    11: (-1.72566, 1.81602e-04, -1.20965e-07, 6.95581e-09),
    12: (2413.31, 1.1666e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.857, 1.3, (1.8061, 33.3)),  # 1
        (37.83, 4.5, (1.497, 81.5)),
        (-141.341, d3, None),
        (58.929, 0.8, (1.883, 40.8)),
        (9.135, 4.7, None),  # 5
        (-38.148, 0.7, (1.83481, 42.7)),
        (48.83, 0.2, None),
        (19.201, 2.0, (1.94595, 18)),
        (85.832, d9, None),
        (0.0, d10, None),  # 10: stop
        (9.165, 4.0, (1.58313, 59.4)),
        (-399.369, 1.08, None),
        (21.313, 0.7, (1.84666, 23.9)),
        (9.387, 1.5, None),
        (62.005, 2.5, (1.48749, 70.2)),  # 15
        (-13.852, 0.3, None),
        (0.0, d17, None),
        (-51.666, 1.0, (1.48749, 70.2)),
        (21.049, d19, None),
        (15.276, 2.0, (1.48749, 70.2)),  # 20
        (679.825, d21, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
