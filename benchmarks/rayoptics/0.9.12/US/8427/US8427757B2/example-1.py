"""US8427757B2/example-1: zoom lens, 13 elements, 5.1 to 48.99 mm, f/3.78 to 6.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d13, d16, d19
    1: (5.1, 3.78, 0.74, 16.65, 5.09, 0.41),
    2: (15.33, 4.03, 10.54, 6.85, 1.68, 3.82),
    3: (48.99, 6.47, 17.23, 0.16, -0.002, 5.498),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, -4.55193e-05, 2.1297e-07, -5.68692e-09, 3.58892e-11),
    6: (0.0, -4.03682e-05, 8.17547e-08, -4.79231e-09, 1.91112e-11),
    9: (0.022, -1.54045e-05, 8.5792e-05, -5.27561e-06, 1.28547e-07),
    10: (0.0, -0.000897191, 9.33285e-05, -5.04541e-06, 1.21119e-07),
    14: (-0.21, -0.000177237, -1.84408e-06, 1.91057e-07, -2.01819e-09),
    15: (-0.75, 2.90516e-06, -7.58964e-07, 1.91447e-07, -2.60774e-09),
    17: (-0.069, -0.000278165, 3.98997e-06, 2.69493e-07, 1.14659e-09),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (59.401, 0.3, (2.00069, 25.46)),  # 1
        (13.48, 2.8, None),
        (0.0, 12.0, (1.90366, 31.32)),
        (0.0, 0.4, None),
        (1232.087, 1.62, (1.6935, 50.81)),  # 5
        (-22.751, 0.2, None),
        (18.049, 3.18, (1.497, 81.54)),
        (-37.859, d8, None),
        (-9.26, 0.3, (1.902, 25.1)),
        (8.56, 0.4, None),  # 10
        (13.967, 1.76, (1.94595, 17.98)),
        (-7.799, 0.3, (1.883, 40.76)),
        (17.106, d13, None),
        (9.276, 1.9, (1.64, 60.08)),
        (-32.298, 1.33, None),  # 15
        (0.0, d16, None),  # 16: stop
        (12.089, 3.43, (1.497, 81.54)),
        (-5.538, 0.3, (1.81474, 37.03)),
        (-9.8, d19, None),
        (6676.747, 0.3, (2.00069, 25.46)),  # 20
        (4.278, 1.97, (1.48749, 70.23)),
        (86.346, 8.45, None),
        (27545.921, 0.3, (1.788, 47.37)),
        (11.263, 2.22, (2.00178, 19.32)),
        (-27.676, 0.2, None),  # 25
        (0.0, 0.5, (1.5488, 67)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.37, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
