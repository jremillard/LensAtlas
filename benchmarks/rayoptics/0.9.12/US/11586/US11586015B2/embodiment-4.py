"""Miniature camera lens, 6 elements, 2.95 mm, f/1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.1598326, 0.102029578, 0.274633817, -1.31769105, 3.03391765, -3.95992105, 2.95622266, -1.19288563, 0.201368819),
    3: (0.0, -0.6369551, 2.86695314, -9.5830525, 21.6978878, -30.6951913, 25.2709957, -10.4006568, 1.37246107, 0.0),
    4: (-4.40393732, -0.51204374, 3.21990919, -12.8885822, 35.8715352, -71.0259588, 97.9421948, -89.7313425, 48.9687632, -12.035051),
    5: (1.91421711, 0.145638498, -1.43923065, 5.58768042, -13.5668214, 20.811283, -19.6611716, 10.3982198, -2.36349605, 0.0),
    6: (-98.9999673, 0.261030153, -3.03293916, 12.5698892, -33.8843785, 63.9791496, -82.4996604, 68.5510905, -32.8827775, 6.8748258),
    7: (-3.54935318, -0.2172608, 0.353208769, -1.01707615, 3.58513862, -7.49411912, 9.04580497, -6.11919157, 2.0844884, -0.26806353),
    8: (0.0, -0.07978167, 0.08664815, -0.00387378, -1.23682268, 4.64918662, -8.64915371, 8.79525636, -4.45798546, 0.849938617),
    9: (-1.76527394, -0.13828067, 0.075783532, 0.13455266, -0.81016726, 1.05722949, 0.003352049, -1.3316086, 1.29673744, -0.39337871),
    11: (-6.57207129, -0.25336227, 0.55021389, -0.68040551, 0.42033188, 0.230220326, -0.53360342, 0.311361424, -0.09220729, 0.009892929),
    12: (-0.88730176, -0.48623482, 0.493955505, -0.42589963, 0.257979646, -0.0831965, 0.008184773, 0.002484068, -0.00075966, 6.03e-05),
    13: (-4.49100937, -0.24052702, 0.24531222, -0.19062251, 0.101095, -0.03545966, 0.007883065, -0.00102401, 6.55e-05, -1.25e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (0.0, 0.25, 1.63915),
    (28.954, 0.025, None),
    (1.991, 0.712, 1.54401),
    (-2.552, 0.025, None),  # 5
    (2.801, 0.21, 1.6504),
    (1.255, 0.407, None),
    (-59.51, 0.31, 1.61444),
    (-90.996, 0.148, None),
    (-8.649, 0.49, 1.54401),  # 10
    (-1.044, 0.238, None),
    (3.142, 0.35, 1.54401),
    (0.783, 0.366, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.52, None),  # 15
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
