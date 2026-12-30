"""Camera lens, 6 elements, 4.4 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-1.103261, -0.055873, -0.004575, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.581197, -0.076873, 0.0068724, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-2.005219055, 0.008428997, 0.008076355, -0.001555702, -0.000784321, 0.0, 0.0, 0.0, 0.0),
    4: (1.1174162, -0.000746, -0.020457, 0.0137992, -0.00294, 0.0, 0.0, 0.0, 0.0),
    5: (3.8991602, -0.044985, -0.012649, 0.0185321, 0.0004963, -0.001707, 0.0, 0.0, 0.0),
    6: (-4.653247, -0.02057, 0.0036941, 0.0031247, 0.0025303, 0.0012599, 0.0, 0.0, 0.0),
    7: (3.7945214, -0.019625, -0.030528, 0.0506201, -0.024504, 0.0086137, 0.0, 0.0, 0.0),
    8: (-13.43453, 0.007927, -0.219395, 0.3553648, -0.291551, 0.1558382, -0.051224, 0.0078261, 0.0),
    9: (-3.0, 0.07491303, -0.22439908, 0.29035207, -0.21758726, 0.09828589, -0.02507027, 0.00267779, 0.0),
    10: (-0.416597, 0.1919086, -0.232184, 0.2009583, -0.122647, 0.0526059, -0.014356, 0.0022741, -0.000184),
    11: (-1.0, -0.173202, -0.002696, 0.0245903, -0.005765, 0.000396, 0.0, 0.0, 0.0),
    12: (-3.820054, -0.124615, 0.0635906, -0.025596, 0.00744, -0.00141, 0.000153, -6.4e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8637138, 0.23, 1.5441),  # 1
    (2.877446, 0.1694916, None),
    (2.215542, 0.7797962, 1.5441),
    (-5.170679, 0.06, None),
    (67.433425, 0.4654258, 1.632),  # 5
    (3.184439, 0.5111926, None),
    (-3.740586, 0.302775, 1.5441),
    (-3.562462, 0.06, None),
    (1197.4801, 1.4681611, 1.5441),
    (-1.76099, 0.1504279, None),  # 10
    (4.5897101, 0.4257628, 1.5441),
    (1.0176819, 0.3859835, None),
    (0.0, 0.21, 1.516798),
    (0.0, 0.5992088, None),
    (0.0, 0.0007647, None),  # 15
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
