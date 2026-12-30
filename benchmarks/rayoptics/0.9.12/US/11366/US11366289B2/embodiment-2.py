"""Miniature camera lens, 7 elements, 5.13 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.6766, -0.020065, -0.0012331, -0.0024268, 0.0046313, -0.0042553, 0.0021478, -0.00061417, 9.5586e-05, -6.3373e-06),
    3: (-0.6106, -0.040002, -0.012334, 0.0064851, -0.00065259, -0.0016527, 0.0016555, -0.00069263, 0.00013847, -1.0784e-05),
    4: (-0.0674, -0.016085, -0.013312, 0.0033328, -0.0011514, 0.00053696, 0.00039376, -0.00034402, 8.5253e-05, -7.0628e-06),
    5: (81.4373, -0.0074478, 0.015492, -0.036188, 0.033365, -0.017808, 0.0059324, -0.0012274, 0.00014498, -7.4398e-06),
    6: (-0.0939, -0.0595, 0.032658, -0.031429, 0.019106, -0.0051592, -0.0007291, 0.00085367, -0.00020341, 1.6505e-05),
    7: (-0.0122, -0.065301, 0.02347, -0.0092232, -0.0035203, 0.0073551, -0.0048621, 0.00166, -0.00028967, 2.0287e-05),
    8: (-99.0, -0.016852, 0.0099995, -0.016735, 0.016624, -0.011342, 0.0050933, -0.001478, 0.00024559, -1.7517e-05),
    9: (-0.424, -0.045086, 0.021695, -0.011722, 0.0050409, -0.0011441, -0.00010205, 0.0001253, -2.8798e-05, 2.3091e-06),
    10: (-1.0338, 0.017563, -0.0030816, 0.0043984, 0.00035023, -0.0021646, 0.0014458, -0.00045156, 6.886e-05, -4.1517e-06),
    11: (-0.7914, -0.020785, 0.01639, -0.0056947, 0.0020526, -0.00069707, 0.00018045, -2.1391e-05, 7.3469e-08, 1.0788e-07),
    12: (-1.4488, -0.035288, 0.017338, -0.011885, 0.004425, -0.0010559, 0.00016221, -1.5215e-05, 7.9114e-07, -1.753e-08),
    13: (-1.4338, 0.010929, -0.0060528, -0.0022474, 0.001538, -0.00039204, 5.6424e-05, -4.806e-06, 2.2505e-07, -4.4441e-09),
    14: (-1.1171, -0.14211, 0.044504, -0.012054, 0.0028189, -0.00048744, 5.6415e-05, -4.0916e-06, 1.676e-07, -2.9495e-09),
    15: (-1.0057, -0.15633, 0.055132, -0.016679, 0.0037397, -0.00058485, 6.0559e-05, -3.893e-06, 1.3941e-07, -2.1151e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2699, None),  # 1
    (3.0945, 0.3695, 1.57),
    (2.789, 0.2192, None),
    (3.0863, 0.8491, 1.55),
    (-19.2772, 0.035, None),  # 5
    (3.0057, 0.3, 1.68),
    (2.068, 0.6691, None),
    (98.9018, 0.764, 1.55),
    (-5.0967, 0.2312, None),
    (-1.9639, 0.5258, 1.68),  # 10
    (-2.8171, 0.035, None),
    (1.9766, 0.5614, 1.55),
    (2.5335, 0.7444, None),
    (1.9234, 0.5156, 1.54),
    (1.4547, 0.4308, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.84, None),  # 17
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
