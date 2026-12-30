"""Miniature camera lens, 5 elements, 4.456 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.6073705, 0.0, 0.02287208, 0.0, -0.001697951, 0.0, 9.474472e-05, 0.0, -6.644061e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.1905279, 0.0, 0.02710676, 0.0, 0.002892146, 0.0, -0.0003745882, 0.0, -2.487374e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -0.002634395, 0.0008648176, -0.005381809, 0.00334594, 0.002770392, -0.005397687, 0.000181573, 0.005910674, -0.000410992, -0.003516904, 6.986981e-06, 0.0009771793, 0.0001143891, -7.726584e-05),
    4: (0.0, -0.003303328, -0.00486944, -0.006573862, 0.00524089, 0.003462952, 0.001397841, -3.206194e-06, 0.0004960859, 0.001486206, 0.0008707457, -0.0001790178, -0.001133289, -0.001708515, 0.0),
    6: (-0.94207818, 0.0, -0.03275703, 0.0, 0.08160726, 0.0, -0.0383846, 0.0, -0.03016886, 0.0, 0.002373142, 0.0, 0.04850461, 0.0, -0.02685843),
    7: (-0.7868851, 0.0, -0.08834143, 0.0, 0.1475965, 0.0, -0.108228, 0.0, 0.06920765, 0.0, -0.02555822, 0.0, -0.002783606, 0.0, 0.004240195),
    8: (-0.3887392, 0.0, -0.126809, 0.0, 0.07265906, 0.0, -0.03912788, 0.0, 0.0100362, 0.0, 0.001426221, 0.0, -0.002268674, 0.0, 0.0005194271),
    9: (-0.7277978, 0.0, -0.02718637, 0.0, -0.01636768, 0.0, 0.01571206, 0.0, -0.004224071, 0.0, -0.001288271, 0.0, 0.0008261258, 0.0, -0.0001204588),
    10: (-35.92171, 0.0, -0.163484, 0.0, 0.04865499, 0.0, -0.002541647, 0.0, -0.001344589, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-26.67483, 0.0, -0.07268591, 0.0, 0.01315563, 0.0, -0.0008132254, 0.0, -0.0001556173, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.8522, 0.505, 1.6317),  # 1
    (-12.9913, 0.1, None),
    (1.8384, 1.243, 1.5691),
    (-13.5572, -0.014, None),
    (0.0, 0.787, None),  # 5
    (-1.9869, 0.57, 1.6317),
    (-5.6552, 0.336, None),
    (2.7081, 0.748, 1.5311),
    (46.5321, 0.568, None),
    (-8.3124, 0.43, 1.5311),  # 10
    (2.948, 0.505, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.066, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
