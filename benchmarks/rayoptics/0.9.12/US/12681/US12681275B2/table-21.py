"""Wide-angle lens, 6 elements, 2.667 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-2.32772, 0.014068, -0.011487, 0.0056085, -0.0014195, 0.00015116, 2.6467e-05, -1.371e-05, 2.2226e-06, -1.3291e-07),
    4: (-108.276, 0.046253, -0.086102, 0.091327, -0.063908, 0.031158, -0.010248, 0.0021587, -0.00026393, 1.4263e-05),
    5: (-4.27114, 0.050811, -0.082152, 0.093126, -0.07156, 0.038128, -0.013619, 0.0031029, -0.00040801, 2.3542e-05),
    6: (-17.9224, 0.01071, -0.0035254, 0.003919, -0.0045328, 0.0042904, -0.0025646, 0.00093215, -0.00018882, 1.621e-05),
    7: (-6.74372, 0.016314, -0.0027305, -0.0033994, 0.0056994, -0.0053939, 0.0025428, -0.00058812, 3.8309e-05, 4.0344e-06),
    8: (-5.20239, -0.12832, 0.17733, -0.17914, 0.12048, -0.054534, 0.016117, -0.0029314, 0.00029053, -1.1511e-05),
    9: (0.226653, -0.1626, 0.23117, -0.22471, 0.15617, -0.075081, 0.024245, -0.0049865, 0.00058884, -3.0328e-05),
    10: (-90.3576, -0.076617, 0.070281, -0.048455, 0.026881, -0.010572, 0.0028167, -0.00048027, 4.7187e-05, -2.0324e-06),
    11: (-3.15808, -0.013311, 0.0030668, -0.00090861, 0.00020598, -3.0241e-05, 2.8252e-06, -1.6149e-07, 5.1466e-09, -7.0082e-11),
    12: (33.8016, -0.012047, 0.003332, -0.0011177, 0.00023609, -3.0409e-05, 2.4376e-06, -1.1877e-07, 3.219e-09, -3.6713e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.267, 0.499, 1.6936),  # 1
    (2.53, 2.578, None),
    (-2.114, 0.872, 1.5444),
    (-8.377, 0.104, None),
    (5.467, 1.077, 1.8017),  # 5
    (-7.092, 1.383, None),
    (5.484, 1.873, 1.5444),
    (-2.324, 0.143, None),
    (-3.256, 0.815, 1.67),
    (24.251, 2.209, None),  # 10
    (4.052, 1.948, 1.5444),
    (29.49, 0.279, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.773, None),  # 14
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
