"""Wide-angle lens, 9 elements, 5.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.818, 0.015722, -0.0057808, 0.0010371, -0.0013893, 0.00080429, -0.00023812),
    2: (-75.4401, 0.0040365, -0.016673, 0.013085, -0.0052146, 0.001052, -0.00020543),
    3: (-9.9241, 0.0017199, -0.013537, 0.015828, -0.0067378, 0.0023212, -0.00042796),
    4: (10.8471, 0.0028662, -0.020397, 0.013435, -0.0075796, 0.0045799, -0.00095866),
    5: (-19.0, -0.023916, 0.0026524, -0.010759, 0.008406, -0.0016175, -3.7121e-05),
    6: (-6.7546, -0.021388, 0.015326, -0.013433, 0.0091345, -0.0028621, 0.0003144),
    7: (-6.9733, -0.0073435, 0.0027367, -0.0011032, 0.00032515, -6.5138e-05, 4.0223e-06),
    8: (-90.0, -0.015401, 0.0019688, -0.0010726, -1.8355e-05, 8.4217e-05, -1.8389e-05),
    9: (-27.353, -0.014349, -0.0038272, 0.0044097, -0.002331, 0.00049472, -3.7464e-05),
    10: (90.0, -0.04351, 0.017838, -0.0091967, 0.0024807, -0.00038138, 2.8943e-05),
    11: (-1.4466, 0.038716, -0.014659, 0.0011259, 0.00044782, -0.00010015, 5.652e-06),
    12: (-2.8493, 0.023903, -0.017686, 0.0066077, -0.0014412, 0.00017273, -8.3423e-06),
    13: (-0.936, -0.029854, 0.0035802, -0.00062444, 6.738e-05, -1.0037e-05, 5.3524e-07),
    14: (-60.3987, 0.017578, -0.012214, 0.0031532, -0.00050678, 4.5038e-05, -1.6316e-06),
    15: (0.8602, -0.0040673, -8.92e-05, 0.00020011, -3.6818e-05, 2.9662e-06, -8.6422e-08),
    16: (-6.8346, 0.0034439, -0.0011246, 0.00085582, -0.00019748, 1.7179e-05, -5.1643e-07),
    17: (43.8055, -0.033794, -0.0026167, 0.0016603, -0.00023296, 1.5675e-05, -4.2951e-07),
    18: (-5.6107, -0.020825, 0.0028131, -0.00022814, 1.09e-05, -2.9835e-07, 3.513e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.381, 0.374, 1.54),  # 1
    (7.7787, 0.1, None),
    (7.7597, 0.261, 1.54),
    (11.1659, 0.0887, None),
    (5.4686, 0.2, 1.64),  # 5
    (3.8946, 0.3762, None),
    (7.9732, 0.6705, 1.54),
    (19.2913, 0.3484, None),
    (8.5498, 0.6357, 1.54),
    (-33.474, 0.1, None),  # 10
    (-3.1977, 0.2, 1.64),
    (-6.8202, 0.2172, None),
    (2.6761, 0.5666, 1.54),
    (8.5883, 0.5888, None),
    (-6.582, 0.3292, 1.54),  # 15
    (-2.5408, 0.7593, None),
    (-27.135, 0.35, 1.54),
    (1.9225, 0.4344, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.3, None),  # 20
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
