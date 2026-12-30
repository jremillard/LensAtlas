"""Miniature camera lens, 4 elements, 4.86 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.01072644, 0.01838989, -0.01120705, 0.00185685, -0.00242617, -0.00046308, -0.00034961),
    2: (-1305.96793, -0.06279411, -0.01763769, 0.01544627, -0.00409325, -0.00059032, 0.0),
    3: (3.03239511, -0.06908079, 0.01037376, -0.03496048, 0.05621924, -0.02629639, 0.00412339),
    4: (-0.35011579, 0.00205137, 0.00550642, -0.00917968, 0.00604146, 0.00723858, -0.00346392),
    5: (12.18532886, 0.06123213, -0.01934789, 0.01421314, -0.0057662, 0.00031621, 0.00023828),
    6: (-5.21074495, -0.02290518, 0.01943752, 0.00171549, -0.00140683, -2.655e-05, 2.786e-05),
    7: (81.83620738, -0.07469087, 0.00777992, 0.00416899, -0.00154534, 0.00019355, -6.48e-06),
    8: (-7.1805299, -0.05132788, 0.01330203, -0.00322747, 0.00041323, -2.165e-05, -6.8e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.12423, 0.93458, 1.5199),  # 1
    (37.39501, 0.16594, None),
    (5.88465, 0.50792, 1.6379),
    (3.05524, 0.83653, None),
    (-5.55943, 0.80042, 1.54413),  # 5
    (-1.48018, 0.08598, None),
    (21.83976, 0.80006, 1.53438),
    (1.55264, 1.1342, None),
    (0.0, 0.15, 1.45844),
    (0.0, 0.3, None),  # 10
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
