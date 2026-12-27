"""US11280987B2/example-6: zoom lens, 27 elements, 10.127 to 410.125 mm, f/2.08 to 3.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27

POSITIONS = {  # focal length, F-number, d10, d12, d21, d26
    1: (10.127, 2.08, 1.2, 1.5, 134.482, 7.825),
    2: (221.07, 2.07, 18.415, 111.515, 0.516, 14.561),
    3: (410.125, 3.85, 16.632, 120.298, 7.351, 0.725),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    13: (0.0, 2.1692714e-06, 3.4930233e-08, -8.9050327e-10, 1.2599252e-11, -1.1429267e-13, 6.6756614e-16, -2.4025793e-18, 4.8120756e-21, -4.0836657e-24),
}  # fmt: skip


def rows(d10, d12, d21, d26):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1344.68515, 3.0, (1.81132, 45.33)),  # 1
        (152.80054, 2.401, None),
        (156.8448, 14.908, (1.43387, 95.18)),
        (-552.26231, 10.384, None),
        (225.18434, 8.278, (1.43387, 95.18)),  # 5
        (-8234.81947, 0.12, None),
        (176.48076, 7.603, (1.43387, 95.18)),
        (667.99064, 0.12, None),
        (138.30272, 12.85, (1.43387, 95.18)),
        (-2318.75979, d10, None),  # 10
        (-3090.11707, 2.55, (1.497, 81.54)),
        (1653.80284, d12, None),
        (-226.32305, 1.1, (1.91082, 35.25)),
        (22.62445, 6.164, None),
        (-61.25738, 4.461, (1.89286, 20.36)),  # 15
        (-22.56043, 0.96, (1.89386, 38.61)),
        (-135.92828, 0.257, None),
        (-106.75108, 0.96, (1.89999, 27.11)),
        (141.7536, 0.12, None),
        (56.95783, 3.5, (1.87944, 26.21)),  # 20
        (-123.82822, d21, None),
        (-125.92852, 2.961, (1.9, 20)),
        (-39.37507, 0.97, (1.9, 38)),
        (-219.79688, 1.647, None),
        (-53.94708, 0.96, (1.88299, 40.77)),  # 25
        (-210.52928, d26, None),
        (0.0, 2.044, None),  # 27: stop
        (-312.05014, 4.255, (1.70518, 57.84)),
        (-51.31103, 0.12, None),
        (84.98369, 5.275, (1.58185, 70.48)),  # 30
        (-123.91585, 3.796, None),
        (161.34981, 3.244, (1.6956, 59.05)),
        (-185.74994, 0.12, None),
        (126.05105, 5.447, (1.59104, 68.92)),
        (-61.08597, 1.28, (1.85659, 22.46)),  # 35
        (374.54798, 13.441, None),
        (-57.12315, 1.0, (1.85437, 42.56)),
        (65.7864, 2.799, None),
        (39.88351, 2.834, (1.9, 20)),
        (65.838, 58.845, None),  # 40
        (346.71348, 3.46, (1.76584, 26.71)),
        (-82.92558, 1.0, None),
        (83.75895, 1.05, (1.88152, 39.85)),
        (25.54291, 6.789, (1.63537, 63.5)),
        (-275.2849, 1.3, None),  # 45
        (-66.45113, 5.896, (1.48749, 70.24)),
        (-21.38581, 1.402, (1.83465, 40.1)),
        (-72.15254, 0.175, None),
        (144.68253, 6.507, (1.48749, 70.24)),
        (-33.42454, 0.0, None),  # 50
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 11.942, None),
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
print(json.dumps(out))
