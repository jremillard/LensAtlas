"""Miniature camera lens, 6 elements, 5.99 mm, f/2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3052, 0.010527, -0.016333, 0.054439, -0.081174, 0.066869, -0.024246, -0.0021786, 0.0044518, -0.0010068),
    2: (26.3028, -0.012643, 0.13887, -0.33289, 0.58318, -0.7292, 0.60336, -0.31012, 0.088846, -0.010743),
    3: (-38.4252, -0.10965, 0.37011, -0.72554, 1.0948, -1.2641, 1.0435, -0.56393, 0.17605, -0.023759),
    4: (-70.0653, 0.025637, 0.053031, -0.27935, 1.016, -2.4162, 3.4757, -2.9485, 1.3601, -0.2641),
    5: (-10.6269, -0.072133, -0.31106, 3.105, -16.65, 50.6, -95.824, 110.19, -70.284, 19.051),
    6: (-86.2943, -0.49001, 2.4686, -7.7795, 16.959, -25.836, 26.878, -18.845, 8.2739, -1.7145),
    7: (-55.3499, -0.40068, 1.4106, -3.0311, 2.4259, 6.6783, -21.789, 26.681, -15.88, 3.8373),
    8: (-18.9997, -0.27273, 0.65962, -1.5369, 3.3663, -5.1906, 5.5011, -3.8897, 1.629, -0.29953),
    9: (0.0, -0.0060115, -0.028502, 0.070429, -0.13782, 0.19206, -0.14896, 0.062881, -0.013664, 0.0012013),
    10: (0.0, -0.0029974, 0.010502, -0.036998, 0.041937, -0.029026, 0.014515, -0.0050739, 0.0010359, -8.8926e-05),
    11: (-6.8572, -0.045121, 0.035993, -0.0080853, -0.0069853, 0.0059697, -0.0020346, 0.00036591, -3.4064e-05, 1.2935e-06),
    12: (0.0, -0.076919, 0.043076, -0.025229, 0.013551, -0.0060811, 0.0018964, -0.00037068, 4.0688e-05, -1.8775e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5212, 1.1596, 1.55),  # 1
    (-12.7766, 0.1272, None),
    (-9.6587, 0.24, 1.67),
    (3.8402, 0.6053, None),
    (-5.7648, 0.2592, 1.67),  # 5
    (-2.8484, 0.0444, None),
    (-7.1512, 0.24, 1.55),
    (4.1871, 0.5944, None),
    (-8.7467, 0.2748, 1.55),
    (21.7583, 0.4613, None),  # 10
    (-20.0, 0.6867, 1.64),
    (-20.0, 0.0776, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5594, None),  # 14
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
