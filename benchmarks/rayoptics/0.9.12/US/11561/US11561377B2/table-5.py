"""Miniature camera lens, 5 elements, 3.81 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.00035277, 0.040251, -0.28176, 1.395, -4.2787, 8.0953, -9.2453, 5.8308, -1.5733),
    2: (0.0, -0.12946, 0.078419, 0.88623, -5.5905, 19.089, -39.758, 48.932, -32.461, 8.8553),
    3: (0.0, -0.15884, 0.36276, 0.24753, -1.6648, 0.079149, 12.187, -30.826, 32.599, -13.131),
    4: (0.0, -0.059769, 0.50301, -1.9084, 12.482, -55.298, 147.6, -231.3, 196.99, -70.045),
    5: (0.0, -0.23099, 0.040594, 0.0071942, -2.7095, 16.866, -53.646, 94.417, -88.015, 34.224),
    6: (0.0, -0.16896, 0.029641, -0.46758, 1.8642, -4.6883, 7.3094, -6.8331, 3.4817, -0.71961),
    7: (0.0, 0.013048, -0.10652, 0.1643, -0.2197, 0.20778, -0.14012, 0.060861, -0.014368, 0.0013741),
    8: (-1.894, 0.095468, -0.12468, 0.1177, -0.027769, -0.024893, 0.020312, -0.0063052, 0.0009369, -5.5208e-05),
    9: (0.0, -0.10204, -0.026643, 0.1239, -0.084142, 0.029892, -0.0064433, 0.00085562, -6.5028e-05, 2.1851e-06),
    10: (-1.0, -0.23592, 0.15524, -0.084021, 0.034757, -0.010474, 0.0021648, -0.00028871, 2.2387e-05, -7.6493e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3484, 0.6048, 1.55),  # 1
    (5.6575, 0.0764, None),
    (173.5061, 0.23, 1.67),
    (4.3119, 0.298, None),
    (25.6, 0.3774, 1.55),  # 5
    (-24.0714, 0.5322, None),
    (-17.5436, 0.5272, 1.55),
    (-1.6861, 0.4982, None),
    (-2.4231, 0.3077, 1.54),
    (2.4302, 0.3118, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3862, None),  # 12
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
