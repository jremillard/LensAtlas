"""Miniature camera lens, 4 elements, 4.88 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.9950652, 0.018367277, -0.01144917, 0.00184325, -0.00237814, -0.00043284, -0.00035181),
    2: (-1701.21745, -0.06279352, -0.01766232, 0.015362595, -0.00412161, -0.00055743, 0.0),
    3: (2.992484, -0.06911947, 0.010362833, -0.03495753, 0.056227525, -0.02630633, 0.004111307),
    4: (-0.259497, 0.002537177, 0.005646072, -0.00933221, 0.005958687, 0.007204493, -0.00347005),
    5: (12.312724, 0.061258053, -0.019455, 0.014163829, -0.00577455, 0.00032433, 0.000246559),
    6: (-5.3536684, -0.02292847, 0.019427301, 0.00174459, -0.00139355, -2.229e-05, 2.9414e-05),
    7: (80.986032, -0.07366563, 0.007658314, 0.004073979, -0.00157351, 0.000186398, -8.22e-06),
    8: (-7.16090373, -0.05162849, 0.013487546, -0.00312376, 0.000411202, -2.234e-05, -8.3e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.12473, 0.94496, 1.51956),  # 1
    (35.44602, 0.15571, None),
    (5.82115, 0.48504, 1.63193),
    (3.05136, 0.76322, None),
    (-5.54887, 0.85, 1.54413),  # 5
    (-1.47815, 0.06849, None),
    (19.78671, 0.79416, 1.53438),
    (1.55091, 1.23784, None),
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
