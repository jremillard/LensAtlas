"""Miniature camera lens, 6 elements, 3.364 mm, f/2.736. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0067598, -0.18785, 3.3888, -38.018, 244.27, -946.48, 2176.8, -2738.5, 1451.1),
    2: (0.0, -0.053967, -0.0028063, -1.1661, 11.221, -70.837, 268.85, -600.17, 721.97, -360.77),
    3: (0.0, -0.15831, 0.050099, -0.84688, 3.0353, -6.2525, 4.2587, 6.4339, -13.135, 6.7785),
    4: (0.0, -0.15376, 0.25413, -0.67289, 0.60417, 1.9732, -7.4225, 10.56, -7.1788, 1.9408),
    5: (0.0, -0.15095, -0.14137, 1.9108, -8.2455, 19.815, -28.369, 23.752, -10.647, 1.944),
    6: (0.0, -0.15843, 0.040405, 0.32285, -1.2301, 2.4973, -3.3379, 2.9066, -1.4487, 0.30529),
    7: (0.039599, -0.27641, 2.2335, -7.4747, 16.942, -25.43, 24.686, -14.792, 4.9486, -0.70573),
    8: (0.30877, -0.404, 1.7278, -4.5174, 7.9981, -9.2253, 6.8338, -3.1179, 0.79459, -0.086617),
    9: (0.4576, 0.16203, -0.44773, 0.46995, -0.2342, -0.014104, 0.070003, -0.031101, 0.0058193, -0.00041373),
    10: (15.673, 0.49548, -1.143, 1.5104, -1.2407, 0.65019, -0.21858, 0.045685, -0.0053985, 0.00027496),
    11: (-4.0488, -0.32585, -0.032319, 0.24275, -0.1666, 0.054943, -0.0097328, 0.00085566, -2.2632e-05, -8.3596e-07),
    12: (-3.562, -0.26972, 0.19773, -0.099285, 0.031365, -0.005096, 1.7199e-05, 0.00014082, -2.168e-05, 1.0766e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.523, 0.395, 1.5352),  # 1
    (6.266, 0.445, None),
    (11.587, 0.3, 1.6713),
    (2.872, 0.109, None),
    (4.242, 0.421, 1.5354),  # 5
    (44.631, 0.174, None),
    (-1.529, 0.3, 1.6506),
    (-1.948, 0.069, None),
    (2.985, 0.572, 1.5353),
    (-11.403, 0.086, None),  # 10
    (1.085, 0.43, 1.5598),
    (0.703, 0.313, None),
    (0.0, 0.21, 1.5163),
    (0.0, 0.611, None),  # 14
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
