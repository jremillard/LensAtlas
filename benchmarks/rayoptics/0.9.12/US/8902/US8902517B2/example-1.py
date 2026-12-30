"""Miniature camera lens, 5 elements, 4.325 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-0.5995552, 0.0, 0.01802036, 0.0, -0.002179541, 0.0, 0.0001028976, 0.0, -4.735551e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-3.850603, 0.0, 0.01932204, 0.0, -0.0002975026, 0.0, -0.0008039206, 0.0, 0.0001619006, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.2101999, -0.008028696, 0.008157224, -0.007974742, 0.001665396, 0.002264486, -0.009202174, 9.780547e-05, 0.0107432, -0.0005945536, -0.007034631, 2.199367e-05, 0.002218232, 0.0001103776, -0.00044546),
    4: (-19.69074, -0.01054013, -0.01935953, -0.02494181, -0.005021814, 0.002937579, 0.003126626, 0.001116364, -0.0006380153, 0.0004477588, -0.0002829541, -0.0009772915, -0.0008358082, 0.0008374519, 0.0),
    6: (-0.3541091, 0.0, -0.0633043, 0.0, 0.04514177, 0.0, -0.01075283, 0.0, 0.01519621, 0.0, 0.004122448, 0.0, 0.001431113, 0.0, -0.009246459),
    7: (2.046584, 0.0, -0.1328139, 0.0, 0.1454744, 0.0, -0.1074482, 0.0, 0.06938496, 0.0, -0.02585333, 0.0, 0.00656977, 0.0, -0.001332093),
    8: (-0.3463647, 0.0, -0.1097254, 0.0, 0.05091273, 0.0, -0.01918079, 0.0, 0.002972246, 0.0, 5.792759e-05, 0.0, -8.670799e-05, 0.0, 3.297403e-06),
    9: (-0.8720309, 0.0, -0.02932357, 0.0, 0.009205255, 0.0, 0.0004678039, 0.0, -0.0004238121, 0.0, -0.0004277536, 0.0, 0.0001775174, 0.0, -1.956909e-05),
    10: (-2.05211, 0.0, -0.0751256, 0.0, 0.007330544, 0.0, 0.00190774, 0.0, -0.0004234187, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-2.044683, 0.0, -0.06655051, 0.0, 0.005904965, 0.0, 0.001149526, 0.0, -0.0002588535, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-13.926, 0.5, 1.5339),  # 1
    (-20.3911, 0.1, None),
    (2.0426, 1.095, 1.5311),
    (22.3258, 0.252, None),
    (0.0, 0.302, None),  # 5
    (-1.7702, 0.649, 1.6317),
    (-4.7761, 0.316, None),
    (1.6884, 0.597, 1.5311),
    (2.7641, 0.549, None),
    (1.4397, 0.5, 1.5311),  # 10
    (1.5254, 0.5, None),
    (0.0, 0.22, 1.5168),
    (0.0, 0.913, None),  # 13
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
