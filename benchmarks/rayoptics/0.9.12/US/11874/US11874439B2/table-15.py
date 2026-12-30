"""Wide-angle lens, 7 elements, 1.24 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-33.0115, 0.080957, -0.04525, 0.017375, -0.00458, 0.000831, -0.0001, 8.34e-06, -4e-07, 8.41e-09),
    2: (7.628, 0.26317, -0.17063, -0.06418, 0.26615, -0.27871, 0.17298, -0.07097, 0.017536, -0.00194),
    3: (-81.2161, 0.028319, -0.12397, 0.31044, -0.45355, 0.41146, -0.23742, 0.08503, -0.01728, 0.001523),
    4: (-99.0, -0.04772, 0.59363, -2.9093, 8.4286, -15.0, 16.618, -11.243, 4.2694, -0.70017),
    5: (1.4411, -0.02394, 0.49443, -1.7218, 2.0957, 0.76661, 15.16, -77.237, 119.37, -63.344),
    6: (5.6386, 0.19091, -0.768, 21.579, -273.49, 2118.7, -9919.2, 27709.0, -42536.0, 27653.0),
    8: (-1.4577, 0.10569, -1.8784, 38.399, -466.68, 3488.9, -16346.0, 46693.0, -74264.0, 50313.0),
    9: (1.3829, -0.39165, 1.2024, -5.866, 20.129, -75.069, 280.01, -734.28, 1085.4, -672.51),
    10: (11.7937, -1.08, 3.384, -16.27, 79.518, -350.86, 1089.1, -2118.2, 2346.8, -1130.2),
    11: (-32.1873, -0.52853, 0.98702, -0.24425, -4.9415, 14.359, -19.106, 13.179, -4.1471, 0.32404),
    12: (-54.244, -0.26768, 0.32316, 1.2987, -8.0188, 20.495, -29.126, 23.782, -10.451, 1.9105),
    13: (-0.144, -0.42757, 1.8021, -4.3859, 7.5437, -9.0212, 7.2685, -3.662, 1.0236, -0.1203),
    14: (-3.1615, -0.3368, 0.028231, -0.13868, 0.60415, -0.8268, 0.54507, -0.18933, 0.033473, -0.00238),
    15: (-1.9921, -0.36267, 0.21226, -0.03709, -0.02964, 0.021648, -0.00638, 0.00097, -7.2e-05, 1.91e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.9, 0.9693, 1.54),  # 1
    (4.5993, 0.7688, None),
    (-11.5296, 1.0869, 1.65),
    (-80.0, 0.01, None),
    (1.4707, 0.4014, 1.65),  # 5
    (2.15, 0.2599, None),
    (0.0, 0.0467, None),
    (2.3188, 0.6395, 1.55),
    (-1.5657, 0.168, None),
    (-3.1764, 0.2832, 1.67),  # 10
    (1.8897, 0.011, None),
    (2.9881, 0.9114, 1.55),
    (-1.4331, 0.3303, None),
    (0.67, 0.2781, 1.54),
    (0.58, 0.4431, None),  # 15
    (0.0, 0.3, 1.52),
    (0.0, 0.15, None),  # 17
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
