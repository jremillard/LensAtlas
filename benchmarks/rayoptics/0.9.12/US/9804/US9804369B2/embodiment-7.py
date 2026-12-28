"""US9804369B2/embodiment-7: zoom lens, 11 elements, 4.82 to 110.69 mm, f/1.65 to 3.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d7, d13, d18, d21
    1: (4.82, 1.65, 34.0, 0.6, 28.93, 9.91, 7.12),
    2: (40.34, 3.17, 4.61, 23.36, 6.17, 3.63, 13.39),
    3: (110.69, 3.5, 1.68, 28.35, 1.17, 14.98, 2.05),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    10: (1.636, 0.0, -5.81393e-05, 0.0, -6.42552e-08, 0.0, -7.21516e-08),
    11: (-24.3612, 0.0, -6.17765e-05, 0.0, -2.06892e-06, 0.0, -1.18192e-09),
    15: (-1.05765, 1.14761e-05, 0.0, 3.804e-06, 0.0, 7.82312e-09, 0.0),
    16: (-14.28, 6.34898e-06, 0.0, 4.89347e-06, 0.0, -2.17641e-08, 0.0),
}  # fmt: skip


def rows(d7, d13, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.667, 1.25, (1.85478, 24.8)),  # 1
        (34.815, 5.8, (1.497, 81.5)),
        (363.768, 0.15, None),
        (36.159, 3.77, (1.497, 81.5)),
        (119.284, 0.1, None),  # 5
        (32.168, 2.75, (1.6968, 55.5)),
        (71.57, d7, None),
        (49.221, 0.5, (1.95375, 32.3)),
        (6.23, 3.81, None),
        (-15.054, 0.45, (1.85135, 40.1)),  # 10
        (26.942, 0.53, None),
        (24.97, 1.76, (1.95906, 17.5)),
        (-31.085, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (10.145, 4.59, (1.58313, 59.5)),  # 15
        (-28.39, 1.81, None),
        (19.093, 0.5, (2.00069, 25.5)),
        (9.428, d18, None),
        (16.746, 3.9, (1.60311, 60.6)),
        (-10.021, 0.5, (2.00069, 25.5)),  # 20
        (-17.101, d21, None),
        (0.0, 1.5, (1.515, 70)),
        (0.0, 3.8, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
