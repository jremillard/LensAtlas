"""Miniature camera lens, 6 elements, 5.54 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.03887271, -0.01297037, 0.07915371, -0.2370504, 0.4200549, -0.4600233, 0.3143361, -0.1305576, 0.03012384, -0.002966001),
    3: (1.9923, -0.04911121, 0.01685119, 0.005221802, 0.01578791, -0.06023189, 0.07172496, -0.04376852, 0.01391139, -0.001832795),
    4: (-1.510628, -0.06691162, 0.05288182, -0.03692956, 0.09044797, -0.1607803, 0.1588219, -0.08936101, 0.02727542, -0.003524579),
    5: (-3.71693, -0.01930058, 0.03827417, -0.09309706, 0.3580981, -0.7156738, 0.8038151, -0.518866, 0.1804497, -0.02614199),
    6: (0.0, -0.02680748, -0.1041149, 0.4312607, -0.9895363, 1.346955, -1.132392, 0.5768355, -0.1640078, 0.02020505),
    7: (0.0, -0.06382906, 0.07631788, -0.1611841, 0.2312258, -0.2271139, 0.1433186, -0.0549891, 0.01144811, -0.0009346054),
    8: (-13.53071, -0.07373183, 0.01736727, -0.01028848, 0.01742645, -0.02092161, 0.01355292, -0.004995022, 0.0009829902, -7.888153e-05),
    9: (-1.157501, -0.06453482, -0.003680386, 0.01398925, -0.009208628, 0.003357198, -0.0006650824, 6.929385e-05, -3.596396e-06, 8.585986e-08),
    10: (0.0, 0.02321091, -0.02315389, 0.009559359, -0.003375757, 0.0007865343, -0.0001053617, 7.755762e-06, -2.838295e-07, 3.75532e-09),
    11: (-4.259776, 0.0396594, -0.02448138, 0.01140769, -0.003488659, 0.0006789704, -8.297586e-05, 6.135859e-06, -2.501042e-07, 4.306482e-09),
    12: (2.412988, -0.05862821, 0.0060042, 0.003185752, -0.0009554134, 0.0001191819, -7.97734e-06, 2.823246e-07, -4.173514e-09, -8.606e-27),
    13: (-8.595942, -0.04099093, 0.009957301, -0.001722808, 0.0002024275, -1.65798e-05, 8.849491e-07, -2.693578e-08, 3.935323e-10, -2.237238e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.521, None),  # 1
    (2.0616, 0.7687, 1.535),
    (6.2092, 0.0953, None),
    (6.8961, 0.3207, 1.671),
    (4.2581, 0.398, None),  # 5
    (15.2696, 0.4356, 1.535),
    (20.982, 0.3842, None),
    (6.0621, 0.403, 1.639),
    (5.4235, 0.4931, None),
    (25.7623, 0.8489, 1.535),  # 10
    (-2.1513, 0.3654, None),
    (-7.8713, 0.635, 1.535),
    (1.9887, 0.3211, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.8184, None),  # 15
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
