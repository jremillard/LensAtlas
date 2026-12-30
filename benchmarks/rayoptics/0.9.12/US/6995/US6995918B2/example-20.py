"""Lithography lens with four mirrors on one axis for 157 nm, 8 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.707002e-08, -8.717359e-13, 1.291774e-17, -8.046083e-23),
    3: (0.0, -1.285216e-08, -4.644289e-12, -1.098284e-15, 4.074896e-20),
    5: (1.853481, -5.942386e-09, -1.921556e-12, -3.991601e-16, 3.066166e-20),
    7: (0.0, -1.285216e-08, -4.644289e-12, -1.098284e-15, 4.074896e-20),
    8: (4.692105, 6.776075e-09, -1.213133e-13, 2.083765e-18, -3.379785e-23),
    9: (0.0, -7.268271e-09, 3.352308e-15, -1.357278e-19, -1.824547e-24),
    11: (1.213373, -1.515625e-10, -6.598956e-15, 2.230167e-19, -3.018642e-24),
    12: (0.0, 2.663004e-09, -5.964634e-12, -3.132031e-15, 3.139422e-19),
    14: (3.81812, -5.33936e-08, -6.525763e-12, -2.026068e-15, 1.112273e-19),
    16: (0.0, 2.663004e-09, -5.964634e-12, -3.132031e-15, 3.139422e-19),
    20: (0.0, -4.537132e-08, -1.444034e-12, -6.237537e-17, -1.225622e-20),
    22: (0.0, 2.25881e-08, -2.784423e-12, -4.694218e-17, 4.207858e-20),
    25: (0.0, 1.0332e-07, -6.071918e-12, -2.759843e-15, -3.195258e-19),
    26: (0.0, -2.135939e-08, -6.495251e-12, -2.642392e-15, -2.96334e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (245.198, 40.746, 1.56),  # 1
    (565.312, 378.944, None),
    (-198.743, 15.0, 1.56),
    (-553.813, 2.806, None),
    (-383.608, -2.806, "mirror"),  # 5
    (-553.813, -15.0, 1.56),
    (-198.743, -358.732, None),
    (6976.362, 386.889, "mirror"),
    (355.685, 51.49, 1.56),
    (-12321.788, 369.283, None),  # 10
    (-1028.093, -343.512, "mirror"),
    (730.908, -15.0, 1.56),
    (-1511.63, -0.1, None),
    (-1023.03, 0.07, "mirror"),
    (-1511.63, 15.0, 1.56),  # 15
    (730.908, 323.513, None),
    (0.0, 39.007, None),
    (302.719, 22.983, 1.56),
    (-6847.78, 21.36, None),
    (145.723, 31.514, 1.56),  # 20
    (618.67, 8.713, None),
    (147.653, 25.174, 1.56),
    (391.95, 8.285, None),
    (121.433, 15.0, 1.56),
    (80.944, 14.809, None),  # 25
    (94.829, 68.564, 1.56),
    (-806.611, 36.0, None),  # 27
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
