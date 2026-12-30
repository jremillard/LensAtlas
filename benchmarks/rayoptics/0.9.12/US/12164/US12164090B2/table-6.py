"""Miniature camera lens, 7 elements, 8.187 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.41  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00087269, -0.00031091, 3.2797e-05, -1.5621e-06, 2.7613e-08, 0.0),
    2: (0.0, 0.0024715, -0.0003781, 1.6752e-05, 2.9336e-06, -1.2545e-07, 3.8122e-09),
    3: (0.0, -5.4069e-05, -2.713e-05, -3.4075e-05, 8.0917e-06, -5.0624e-07, 1.3229e-08),
    4: (0.0, -3.7765e-05, -0.00014151, 2.1995e-05, -1.1665e-06, 7.4978e-09, 0.0),
    6: (0.0, -0.00011615, 0.00011373, -2.9271e-05, 1.8445e-06, 2.7794e-07, -3.0715e-08),
    7: (0.0, 0.0012745, -0.0004937, 6.0726e-05, -4.3818e-06, 6.012e-07, -4.6359e-08),
    8: (0.0, -0.0043778, 0.0016399, -0.00051943, 8.5529e-05, -6.6778e-06, 1.9229e-07),
    9: (0.0, -0.0087285, 0.0026813, -0.00062209, 8.8723e-05, -6.5334e-06, 1.8687e-07),
    10: (0.0, -0.0038704, 0.00060584, -6.2808e-05, 7.7015e-06, -3.9592e-07, 0.0),
    11: (0.0, 0.001787, -0.00065791, 8.7347e-05, -1.5871e-05, 1.5138e-06, -6.3493e-08),
    12: (0.0, 0.020346, -0.0033446, 0.00049601, -5.7561e-05, 3.5539e-06, -9.039e-08),
    13: (-1.704, 0.0070833, -0.0015146, 0.00026107, -2.8204e-05, 1.6215e-06, -3.5765e-08),
    14: (-0.346, -0.013517, 0.0001798, 5.8209e-05, -7.2981e-06, 3.6251e-07, -6.973e-09),
    15: (-4.2, -0.0057461, 0.00031996, -1.3442e-05, 3.1401e-07, -3.5242e-09, 8.0038e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-450.488, 0.78, 1.54472),  # 1
    (6.1328, 1.007, None),
    (22.5431, 1.818, 1.54472),
    (-8.8315, 0.747, None),
    (0.0, 0.623, None),  # 5
    (6.3072, 1.811, 1.54472),
    (-10.5776, 0.282, None),
    (16.3457, 0.5, 1.6567),
    (4.8234, 0.591, None),
    (10.6387, 1.684, 1.54472),  # 10
    (-132.2736, 0.949, None),
    (-3.7291, 1.55, 1.54472),
    (-3.4675, 0.128, None),
    (4.996, 1.717, 1.54472),
    (3.0654, 2.001, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 1.0, None),  # 17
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
