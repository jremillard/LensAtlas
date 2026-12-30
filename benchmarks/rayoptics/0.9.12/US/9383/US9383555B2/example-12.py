"""Camera lens, 6 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0065812237, -0.0012189329, 0.00048783295, -0.00078831726, -0.00013515414, 4.6788496e-05, 1.1343604e-05, 4.3658914e-06),
    7: (-1.0, 0.0027020159, -0.0017092048, -0.0030943202, 0.00065072984, 0.00027561256, -0.00023633081, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -0.001458824, -0.0065566297, 0.00041175512, -0.00024602348, -6.7446332e-05, 2.637446e-05, 5.1266328e-06, -1.2959822e-05),
    10: (-1.0, 0.00082650209, 0.0037142052, 3.174736e-05, -0.0002715652, -6.0626667e-05, 9.059594e-05, 0.0, 0.0),
    11: (-1.0, -0.0049063869, 0.0087327237, 0.0013131993, -0.0020782929, -0.00085642581, 0.00039971646, 0.0, 0.0),
    12: (-1.0, -0.017451774, 0.016748156, -0.0052063245, -0.0015297494, -0.00016125211, 0.000189354, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-17.2921, 1.00005, 1.5891),  # 1
    (3.3261, 1.87115, None),
    (8.958, 3.00019, 1.883),
    (-5.9249, 2e-05, None),
    (0.0, 0.70002, None),  # 5
    (-4.7009, 0.7, 1.6336),
    (7.2258, 0.15, None),
    (4.0101, 2.30004, 1.5339),
    (-3.8689, 0.2, None),
    (-50.0, 1.80007, 1.5339),  # 10
    (-10.1234, 0.6, None),
    (-10.7065, 0.85001, 1.6336),
    (0.0, 2.6, None),
    (0.0, 1.4, 1.5168),
    (0.0, 0.43949, None),  # 15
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
