"""US8023197B2/example-5: zoom lens, 11 elements, 6.36 to 60.69 mm, f/3.09 to 4.86. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d20, d23, d28
    1: (6.36, 3.09, 31.1, 0.76, 10.79, 15.32, 10.47, 6.77, 0.147681),
    2: (22.0, 3.91, 10.1, 7.16, 4.4, 3.83, 19.01, 9.66, 0.151479),
    3: (60.69, 4.86, 3.6, 11.37, 0.3, 0.5, 29.06, 2.95, 0.123757),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.189552, -7.07813e-06, 3.2658e-07, -2.72063e-08, 1.21881e-10),
    15: (-0.386616, -5.99913e-05, -5.94241e-07, -2.36019e-08, 0.0),
    16: (0.0, -1.21343e-05, -9.12993e-07, -2.5759e-08, 0.0),
    21: (0.272477, 1.0898e-05, 9.69793e-08, -4.3076e-09, 1.13668e-10),
}  # fmt: skip


def rows(d5, d11, d13, d20, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.807, 1.2, (1.84666, 23.8)),  # 1
        (20.453, 4.82, (1.59201, 67)),
        (-611.396, 0.05, None),
        (20.069, 3.18, (1.7725, 49.6)),
        (89.142, d5, None),  # 5
        (233.36, 0.7, (2.16, 33)),
        (8.457, 3.22, None),
        (-14.855, 0.7, (1.7725, 49.6)),
        (88.298, 0.05, None),
        (23.504, 1.71, (2.2, 15)),  # 10
        (-629.271, d11, None),
        (0.0, 8.5, (1.834, 37.2)),
        (0.0, d13, None),
        (0.0, 0.0, None),  # 14: stop
        (11.426, 3.73, (1.6935, 53.2)),  # 15
        (-54.07, 2.44, None),
        (-621.928, 0.7, (1.76182, 26.5)),
        (10.119, 1.61, None),
        (24.485, 2.03, (1.61272, 58.7)),
        (-25.706, d20, None),  # 20
        (15.917, 2.4, (1.6968, 55.5)),
        (-63.287, 0.6, (1.84666, 23.8)),
        (86.993, d23, None),
        (0.0, 0.31, (1.54427, 70.6)),
        (0.0, 0.5, (1.494, 75)),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, (1.49831, 65.1)),
        (0.0, d28, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
