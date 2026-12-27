"""US10690895B2/example-13: zoom lens, 16 elements, 12.274 to 98.502 mm, f/4.04 to 4.06. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d14, d22, d25
    1: (12.274, 4.04, 0.667, 39.423, 24.907, 1.946, 4.275),
    2: (34.612, 4.046, 20.688, 19.402, 8.784, 6.28, 16.064),
    3: (98.502, 4.056, 38.892, 1.198, 0.916, 18.564, 11.648),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.6333, 1.8614e-05, -1.2451e-08, 3.9104e-10),
    9: (3.9864, -2.0845e-05, -1.9826e-08, 1.0492e-11),
    15: (0.0, -1.1463e-05, -3.0389e-09, 3.3649e-11),
    16: (0.0, 2.278e-05, -1.3444e-08, 8.02e-11),
}  # fmt: skip


def rows(d5, d13, d14, d22, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (84.112, 2.0, (1.85478, 24.8)),  # 1
        (63.072, 5.787, (1.497, 81.61)),
        (541.14, 0.15, None),
        (54.16, 4.372, (1.497, 81.61)),
        (207.88, d5, None),  # 5
        (163.461, 1.8, (1.883, 40.76)),
        (16.593, 9.402, None),
        (-21.474, 1.2, (1.497, 81.61)),
        (137.235, 0.2, None),
        (332001.25, 5.331, (1.85478, 24.8)),  # 10
        (-27.704, 2.869, None),
        (-18.646, 1.2, (1.8061, 40.92)),
        (-28.723, d13, None),
        (0.0, d14, None),  # 14: stop
        (22.214, 6.638, (1.58313, 59.38)),  # 15
        (-66.357, 0.169, None),
        (57.82, 4.99, (1.54814, 45.79)),
        (-47.153, 1.0, (1.83481, 42.73)),
        (-50.946, 0.217, None),
        (749.388, 1.0, (1.90366, 31.32)),  # 20
        (15.82, 8.703, (1.497, 81.61)),
        (-32.469, d22, None),
        (361.077, 1.0, (1.883, 40.8)),
        (12.943, 3.228, (1.89286, 20.36)),
        (18.839, d25, None),  # 25
        (60.646, 1.0, (1.83481, 42.73)),
        (31.523, 0.3, None),
        (27.131, 6.124, (1.497, 81.61)),
        (-34.293, 20.65, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
