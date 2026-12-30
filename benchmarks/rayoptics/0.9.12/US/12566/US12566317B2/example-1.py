"""Wide-angle lens, 6 elements, 4.12 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-24.6177, -0.056199, 0.071312, -0.22479, 0.60028, -1.1139, 1.3316, -0.97336, 0.39459, -0.067903),
    3: (-0.1769, -0.12774, 0.10619, -0.15408, 0.19666, -0.1854, 0.13496, -0.069035, 0.021049, -0.0028399),
    4: (-0.2603, -0.075395, 0.058508, -0.10037, 0.11098, -0.072708, 0.030443, -0.0073741, 0.00073569, 1.2039e-05),
    5: (0.8459, 0.18247, -0.51644, 0.89416, -1.0586, 0.85469, -0.45876, 0.15599, -0.030345, 0.002582),
    6: (48.7215, 0.14466, -0.49182, 0.77918, -0.83415, 0.61596, -0.30379, 0.094763, -0.016832, 0.0012931),
    7: (-2.1711, -0.012534, -0.032285, 0.035881, -0.019099, 0.0054554, -0.00047509, -0.00019638, 6.6051e-05, -6.4504e-06),
    8: (2.0642, -0.05464, 0.051234, -0.042807, 0.026052, -0.011587, 0.0035619, -0.00070315, 8.3003e-05, -4.7473e-06),
    9: (-62.726, -0.052059, 0.021216, -0.011121, 0.00050522, 0.0027865, -0.0018872, 0.00061383, -0.00010384, 7.3764e-06),
    10: (-85.1986, -0.0078349, 0.01726, -0.023156, 0.018756, -0.0098636, 0.0032507, -0.00065346, 7.4229e-05, -3.6997e-06),
    11: (-1.0385, 0.14033, -0.09653, 0.054651, -0.021301, 0.0058006, -0.0011866, 0.00018664, -1.944e-05, 9.2469e-07),
    12: (99.0, 0.054391, -0.1251, 0.09123, -0.04031, 0.011293, -0.0019947, 0.00021376, -1.2586e-05, 3.094e-07),
    13: (-1.0081, -0.15062, 0.049222, -0.012253, 0.0021511, -0.00025991, 2.1095e-05, -1.1001e-06, 3.3349e-08, -4.467e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0381, None),  # 1
    (6.2968, 0.3075, 1.65),
    (3.0478, 0.0615, None),
    (3.3925, 0.8725, 1.6),
    (-2.5511, 0.0606, None),  # 5
    (-29.464, 0.3785, 1.67),
    (2.9804, 0.1978, None),
    (5.2675, 0.8143, 1.55),
    (7.4831, 0.4559, None),
    (9.5735, 1.0732, 1.55),  # 10
    (-1.413, 0.4221, None),
    (-3105.8984, 0.5, 1.57),
    (1.2951, 0.6344, None),
    (0.0, 0.2961, 1.52),
    (0.0, 0.5255, None),  # 15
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
