"""Miniature camera lens, 6 elements, 3.09 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-20.0, -0.061144, -0.181835, 0.115774, -0.568531, 0.369395, -0.0868706),
    3: (-10.975, -0.147262, -0.149279, 0.0247893, 0.0463826, -0.187289, 0.0459846),
    4: (3.0, -0.0502689, -0.137441, 0.366561, -0.767419, 1.02656, -0.507837),
    5: (-8.31888, 0.0221456, -0.0853743, 0.156738, -0.329701, 0.351493, -0.128533),
    6: (3.0, -0.129568, -0.0128011, 0.272663, -0.310029, 0.120615, 0.0),
    7: (-4.61144, -0.05609, -0.119069, 0.092115, -0.0774412, 0.0343378, 0.0),
    8: (-20.0, 0.0467698, 0.00872886, -0.233486, 0.281228, -0.18018, 0.0471001),
    9: (-1.24742, 0.0836925, -0.0116014, 0.0209376, 0.0101303, -0.00590154, 0.0),
    10: (-0.794805, 0.0443272, 0.0299618, 0.000224467, -0.000924605, -0.00014559, 0.0),
    11: (-15.0534, 0.00522559, 0.0960853, -0.126445, 0.0641841, -0.0174858, 0.00241138),
    12: (-1.0, -0.220772, 0.0436909, 0.00889819, -0.00761184, -0.000597696, 0.00056439),
    13: (-3.09699, -0.113849, 0.0437944, -0.0122963, 0.00182717, -0.000208042, 1.70313e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.021, None),  # 1
    (3.8844, 0.456, 1.535),
    (-1.9422, 0.134, None),
    (5.8113, 0.265, 1.65),
    (1.61917, 0.396, None),  # 5
    (-109.6825, 0.539, 1.535),
    (-3.8163, 0.15, None),
    (-2.29882, 0.384, 1.535),
    (-1.12943, 0.12, None),
    (-1.59185, 0.28, 1.53),  # 10
    (-1.84931, 0.1, None),
    (1.49432, 0.478, 1.53),
    (0.76945, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.191, None),  # 15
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
