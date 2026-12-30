"""Miniature camera lens, 4 elements, 2.68 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2824, 0.0074569, -0.095613, 1.2423, -5.8623, 12.847, -13.603, 5.4441),
    2: (39.7829, -0.055338, 0.024126, -1.6594, 9.0961, -25.489, 34.167, -18.281),
    4: (91.5601, -0.14774, -0.72162, 1.6565, -5.4087, 14.357, -26.295, 20.055),
    5: (-83.1198, -0.027785, -0.21709, -2.0157, 8.9262, -17.485, 16.568, -5.8516),
    6: (-0.846, 0.72333, -2.0252, 3.3328, -3.9654, 5.61, -5.1002, 1.7628),
    7: (-2.7534, -0.13423, -0.90526, 4.0062, -9.5217, 12.65, -8.2701, 2.0948),
    8: (-1.3874, -0.46097, 0.46392, -0.38274, 0.2216, -0.081453, 0.016599, -0.0013968),
    9: (-5.9267, -0.10023, 0.021762, 0.011125, -0.017621, 0.0089432, -0.0022004, 0.00021301),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.47, 0.4422, 1.53),  # 1
    (5.1876, 0.0758, None),
    (0.0, 0.4468, None),
    (-8.1499, 0.235, 1.53),
    (-7.1057, 0.2155, None),  # 5
    (-0.8017, 0.4194, 1.62),
    (-0.754, 0.035, None),
    (1.1245, 0.3928, 1.62),
    (0.8779, 0.611, None),
    (0.0, 0.61, 1.52),  # 10
    (0.0, 0.4476, None),  # 11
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
