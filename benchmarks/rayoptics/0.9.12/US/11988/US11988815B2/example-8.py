"""Miniature camera lens, 6 elements, 2.88 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (2.693645, -0.09203591, 0.5303724, -7.60858, 48.44793, -176.1319, 367.9089, -416.3666, 206.4688, -13.50499),
    3: (0.0, -0.1057204, 0.150343, -3.157436, 21.6769, -87.44531, 209.1924, -293.636, 223.932, -71.77253),
    4: (0.0, -0.226077, 1.31155, -8.960279, 31.81448, -67.8297, 84.92986, -59.50916, 21.75404, -3.891827),
    5: (0.0, -0.06170039, -1.426672, 10.72066, -45.86513, 115.7908, -180.1451, 169.2993, -87.55901, 18.98649),
    6: (0.0, -0.278429, -1.411069, 14.8771, -61.01536, 143.3567, -207.3229, 183.4408, -91.06395, 19.36269),
    7: (0.0, -0.1053741, -0.5720653, 2.888685, -8.305704, 14.27718, -14.64211, 8.880166, -2.960592, 0.42099),
    8: (0.0, 0.3992187, -0.465585, 0.1659183, 0.1212391, -0.1975378, 0.1267587, -0.04686484, 0.009676046, -0.0008514674),
    9: (0.0, 0.5092453, -0.1057145, -0.4074535, 0.488059, -0.2700781, 0.08455074, -0.01500977, 0.001352302, -4.286996e-05),
    10: (-1.08695, 0.7804914, -1.388777, 1.482594, -1.119806, 0.5777621, -0.1938565, 0.04000163, -0.004593684, 0.0002245918),
    11: (0.0, 0.5579223, -0.9293681, 0.8325527, -0.5178188, 0.2216141, -0.06216477, 0.01074351, -0.001029459, 4.170112e-05),
    12: (-2.16993, -0.1607932, -0.122392, 0.2399357, -0.1897259, 0.08408052, -0.02192097, 0.003338849, -0.0002753265, 9.507839e-06),
    13: (-2.324078, -0.2361665, 0.1245717, -0.03871233, 0.005801273, -3.003244e-05, -0.0001185925, 1.662669e-05, -9.311396e-07, 1.868537e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.067, None),  # 1
    (2.0844, 0.4264, 1.535),
    (8.6192, 0.3444, None),
    (24.6921, 0.4957, 1.535),
    (-3.9539, 0.2919, None),  # 5
    (-1.256, 0.22, 1.671),
    (-2.7735, 0.0614, None),
    (17.5296, 0.5393, 1.544),
    (-1.9391, 0.0659, None),
    (19.3393, 0.323, 1.671),  # 10
    (6.3019, 0.1156, None),
    (0.8532, 0.4066, 1.614),
    (0.6911, 0.5142, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.423, None),  # 15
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
