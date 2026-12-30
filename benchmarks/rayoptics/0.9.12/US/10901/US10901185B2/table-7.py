"""Miniature camera lens, 6 elements, 1.26 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-20.327, -0.16875, 0.19864, -1.8547, 9.8054, -30.923, 60.33, -70.627, 45.378, -12.246),
    4: (5.8699, -0.34875, -0.7299, 35.333, -447.85, 3398.6, -16136.0, 46810.0, -75788.0, 52465.0),
    6: (-2.3091, -0.31828, 0.98056, -2.4878, -2.3513, 74.021, -369.95, 915.48, -1136.2, 563.5),
    7: (-1.7161, 1.0116, -19.995, 193.96, -1204.1, 4999.2, -13741.0, 23903.0, -23746.0, 10248.0),
    8: (3.887, 0.76091, -18.941, 181.01, -1064.8, 4191.1, -11009.0, 18414.0, -17649.0, 7350.8),
    9: (-2.9641, -0.39193, 0.29521, 6.6474, -34.36, 79.671, -72.315, -61.182, 187.64, -116.68),
    10: (-6.9726, -0.61351, 3.9952, -24.327, 123.17, -442.33, 1060.7, -1587.8, 1332.0, -477.82),
    11: (30.7648, -0.70551, 1.941, -2.513, -8.3553, 61.465, -169.08, 249.26, -188.98, 57.177),
    12: (-8.7518, -0.20519, -1.6878, 6.6116, -14.638, 22.279, -23.2, 15.565, -5.955, 0.96594),
    13: (-1.1426, -0.7614, 0.35263, 1.1257, -3.2315, 4.3315, -3.4662, 1.671, -0.44627, 0.050512),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.5914, 0.45, 1.59),  # 1
    (1.04, 0.7208, None),
    (-7.1223, 1.0, 1.67),
    (-4.5599, 0.1146, None),
    (0.0, 0.0626, None),  # 5
    (1.1436, 0.5637, 1.55),
    (-1.0213, 0.03, None),
    (-2.5978, 0.22, 1.65),
    (1.1487, 0.0848, None),
    (1.772, 0.4963, 1.55),  # 10
    (-4.9549, 0.419, None),
    (1.0534, 0.3811, 1.54),
    (0.8603, 0.4767, None),
    (0.0, 0.1984, 1.52),
    (0.0, 0.2065, None),  # 15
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
