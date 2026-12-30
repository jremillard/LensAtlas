"""Miniature camera lens, 7 elements, 5.14 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7366, -0.020884, 0.0013456, -0.004196, 0.0038487, -0.0023652, 0.00081411, -0.00013333, 7.3141e-06, 2.0709e-07),
    2: (-0.5772, -0.044945, 0.00037863, -0.0085044, 0.010357, -0.0060697, 0.0022632, -0.00052248, 6.6661e-05, -3.4462e-06),
    3: (0.0738, -0.020441, -0.0090679, 0.0030597, -0.0035181, 0.0039709, -0.0018932, 0.00045026, -5.5883e-05, 3.1454e-06),
    4: (78.096, -0.0041238, 0.0039577, -0.015504, 0.012828, -0.0049167, 0.00066404, 0.00012896, -5.4152e-05, 5.2327e-06),
    5: (0.0362, -0.055354, 0.023074, -0.02169, 0.014692, -0.0053311, 0.00051065, 0.0002735, -8.935e-05, 8.0776e-06),
    6: (0.0064, -0.063329, 0.022512, -0.01403, 0.0055696, -0.0001962, -0.0012096, 0.00062426, -0.00013229, 1.0541e-05),
    7: (-99.0, -0.014395, 0.0077279, -0.014287, 0.014774, -0.0097727, 0.0039725, -0.00096541, 0.00012285, -5.9981e-06),
    8: (-0.9086, -0.031783, -0.003407, 0.0071454, -0.00092314, -0.0008419, 0.00014922, 7.6404e-05, -2.7269e-05, 2.4477e-06),
    9: (-0.949, 0.044734, -0.061276, 0.059532, -0.029829, 0.0086637, -0.0014249, 0.00011352, -1.4714e-06, -2.2917e-07),
    10: (-0.6579, -0.0020401, -0.015896, 0.024895, -0.015795, 0.0060155, -0.0014577, 0.00022326, -1.971e-05, 7.5688e-07),
    11: (-1.4406, -0.047527, 0.019479, -0.0084552, 0.0020962, -0.00027785, 8.0258e-06, 2.5487e-06, -2.9604e-07, 9.6968e-09),
    12: (-1.4117, 0.0046449, -0.0066775, 0.0010532, -1.5068e-05, -2.1407e-05, 4.1287e-06, -3.9264e-07, 1.9459e-08, -3.9266e-10),
    13: (-0.9737, -0.10291, 0.024255, -0.0043262, 0.0005843, -4.3163e-05, 2.0911e-07, 1.9215e-07, -1.1614e-08, 2.1331e-10),
    14: (-0.9857, -0.11409, 0.034444, -0.0087443, 0.0016562, -0.00022471, 2.0658e-05, -1.1998e-06, 3.9347e-08, -5.5228e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.1656, 0.3221, 1.57),  # 1
    (3.0828, 0.1863, None),
    (3.3308, 0.8427, 1.55),
    (-21.4175, 0.05, None),
    (2.9438, 0.2808, 1.68),  # 5
    (2.0464, 0.6331, None),
    (-2228.2708, 0.9125, 1.55),
    (-4.7413, 0.2176, None),
    (-2.2173, 0.4686, 1.68),
    (-3.2753, 0.1106, None),  # 10
    (2.0304, 0.6842, 1.55),
    (2.7531, 1.0186, None),
    (2.6704, 0.5263, 1.54),
    (1.688, 0.4224, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.3941, None),  # 16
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
