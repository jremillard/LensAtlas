"""Miniature camera lens, 6 elements, 5.903 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (19.88964, -0.004389285, -0.01019225, 0.01057971, -0.007502058, 0.002823289, -0.0005453225, 3.757486e-05),
    3: (-5.691422, -0.01076361, 0.003766392, -0.004305212, 0.001381834, -0.0002477427, 2.644413e-05, -2.306551e-06),
    5: (8.409697, -0.06201521, 0.02912899, -0.01922216, 0.00810536, -0.002489938, 0.0004574517, -3.626002e-05),
    6: (0.5393334, -0.07171917, 0.02614006, -0.01141198, 0.002974907, -0.000517762, 6.040088e-05, -3.423159e-06),
    7: (-16.27552, -0.01444273, 0.0002699065, -0.0007441999, 9.385217e-05, 3.883673e-05, -7.373304e-06, 3.414247e-07),
    8: (-0.0001802908, 0.006956247, -0.01917305, 0.009958992, -0.002967654, 0.0004720149, -3.707166e-05, 1.149031e-06),
    9: (-0.1077835, 0.0485258, -0.05060293, 0.02733693, -0.007519023, 0.001112085, -8.355826e-05, 2.505886e-06),
    10: (-24.71856, -0.1596116, 0.07782915, -0.0254886, 0.005789929, -0.0008216869, 6.389045e-05, -2.050156e-06),
    11: (2.53365, -0.1208191, 0.06107873, -0.01945542, 0.003845662, -0.0004643019, 3.093989e-05, -8.597551e-07),
    12: (-0.1070255, 0.08661858, -0.03676763, 0.009084662, -0.001364045, 0.0001273213, -7.007254e-06, 1.865574e-07),
    13: (-89.9808, 0.0431325, -0.02521738, 0.006059937, -0.0008348822, 6.755965e-05, -2.994242e-06, 5.649823e-08),
    14: (-3.332659, -0.01375647, 0.00105645, 1.020157e-06, -8.490673e-06, 7.302147e-07, -2.630087e-08, 3.5826e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (8.488624861, 1.3, 1.544),
    (-6.852713513, 0.0, None),
    (0.0, 0.206, None),
    (7.325343525, 0.3, 1.642),  # 5
    (3.285499885, 0.473, None),
    (7.220255188, 1.162, 1.544),
    (305.205, 0.453, None),
    (-3.005750366, 1.131, 1.544),
    (-4.361067535, 0.025, None),  # 10
    (6.348885088, 0.68, 1.584),
    (-2.977022761, 0.209, None),
    (11.74164183, 1.117, 1.642),
    (1.923425401, 0.772, None),
    (0.0, 0.2, 1.517),  # 15
    (0.0, 1.5, None),  # 16
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
