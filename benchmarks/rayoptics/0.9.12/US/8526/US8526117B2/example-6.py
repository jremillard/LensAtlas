"""US8526117B2/example-6: zoom lens, 14 elements, 3.86 to 36.97 mm, f/1.85 to 3.9. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d26
    1: (3.86, 1.85, 41.97, 1.0, 15.48, 25.39, 2.3, 8.25, 3.96),
    2: (10.09, 3.37, 18.99, 13.34, 5.34, 19.54, 5.95, 10.09, 2.12),
    3: (36.97, 3.9, 5.37, 17.68, 2.5, 2.5, 21.49, 10.27, 1.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.400925, -3.30097e-05, 3.5985e-07, -3.12207e-10),
    16: (0.0, 1.01427e-04, 2.01032e-07, 0.0),
    23: (0.0, 5.1038e-05, -3.13574e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (68.778, 1.3, (1.84666, 23.8)),  # 1
        (33.445, 7.25, (1.51633, 64.1)),
        (364.781, 0.15, None),
        (27.177, 4.52, (1.804, 46.6)),
        (75.983, d5, None),  # 5
        (40.721, 0.9, (1.883, 40.8)),
        (7.468, 4.19, None),
        (-84.784, 0.9, (1.83481, 42.7)),
        (30.882, 1.72, None),
        (-21.404, 0.8, (1.83481, 42.7)),  # 10
        (47.855, 0.15, None),
        (25.992, 2.44, (1.94595, 18)),
        (-59.415, d13, None),
        (0.0, d14, None),  # 14: stop
        (14.11, 4.18, (1.58313, 59.4)),  # 15
        (-27.514, 2.25, None),
        (63.696, 0.8, (1.84666, 23.8)),
        (13.233, 0.44, None),
        (15.794, 4.37, (1.48749, 70.2)),
        (-14.87, d20, None),  # 20
        (-25.983, 1.1, (1.84666, 23.8)),
        (-11.548, 0.7, (1.58313, 59.4)),
        (13.43, d23, None),
        (15.449, 3.49, (1.713, 53.9)),
        (-10.281, 0.8, (1.94595, 18)),  # 25
        (-23.843, d26, None),
        (0.0, 1.94, (1.51633, 64.1)),
        (0.0, 1.97, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
