"""Miniature camera lens, 7 elements, 3.882 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.0642, -0.041487, 0.053052, -0.036089, -0.031778, 0.057431, -0.024041, 0.0025894),
    2: (-4.6042, 0.0091276, -0.020156, 0.020151, -0.012328, -0.015525, 0.024821, -0.0061933),
    3: (-0.86576, -0.061741, 0.046939, -0.017411, -0.0044612, 0.0035251, -0.00063114, -0.00057511),
    4: (0.0, -0.021033, 0.027888, -0.010934, -0.0017736, -0.0056862, 1.8053e-05, -5.5131e-05),
    5: (0.0, -0.0047679, 0.010746, -0.0016195, -0.019465, -0.0033659, -0.00010396, 0.00022572),
    6: (27.343, -0.015392, -0.0078934, -0.013125, -0.0097587, 0.0028138, 0.00010164, -0.0001481),
    7: (0.0, -0.11666, 0.0068838, -0.011517, 0.0078962, -0.0076886, 0.00080536, 0.00014733),
    8: (0.0, -0.10476, 0.019113, -0.0015379, -0.00076866, -0.00029424, 7.679e-05, 1.4968e-05),
    9: (4.6922, 0.00028792, 0.019796, -0.0027319, -0.00062938, -0.00073727, 0.00029368, 6.1359e-07),
    10: (-3.6714, -0.046001, 0.036804, -0.0032488, -0.00049661, -9.6944e-05, 9.9471e-05, 1.0307e-06),
    11: (0.0, -0.028209, 0.0018532, -0.00069505, 5.5007e-05, -1.5719e-05, 1.9947e-05, -6.6895e-08),
    12: (-15.811, -0.01503, -0.0043342, 0.00061073, 1.5405e-05, -3.9619e-07, -7.1504e-07, 1.4807e-09),
    13: (-5.6023, -0.036253, 0.00079892, 0.00032076, 1.8088e-05, 7.0959e-07, -5.5819e-07, 1.4043e-09),
    14: (-5.0902, -0.034447, 0.0049929, -0.00041045, 5.7106e-06, 5.4905e-07, 1.3899e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.694, 0.205, 1.6713),  # 1
    (1.219, 0.093, None),
    (1.932, 0.602, 1.7725),
    (10.954, 0.133, None),
    (207.393, 0.46, 1.5346),  # 5
    (-8.629, 0.564, None),
    (-30.456, 0.28, 1.9229),
    (16.028, 0.174, None),
    (-4.939, 0.81, 1.5346),
    (-0.958, 0.03, None),  # 10
    (-18.767, 0.409, 1.5346),
    (2.643, 0.03, None),
    (2.024, 0.3, 1.5352),
    (0.976, 0.543, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.5, None),  # 16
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
