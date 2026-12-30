"""Camera lens, 8 elements, 11.5 to 27.5 mm, f/2.8 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.56  # no value depends on it

POSITIONS = {  # d4, d13, d17, d19
    1: (8.63, 3.32, 3.03, 0.344158),
    2: (0.85, 2.4, 11.73, 0.326525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.9544, -7.8902e-05, 1.5754e-05, -4.1614e-07, 0.0, 0.0, 0.0),
    2: (-0.7555, -7.9435e-05, 1.6046e-05, -4.3945e-07, 0.0, 0.0, 0.0),
    8: (0.0, -0.00048431, -1.204e-05, -2.2191e-07, 0.0, 0.0, 0.0),
    9: (3.686, -0.00010319, -6.6445e-06, 0.0, 0.0, 0.0, 0.0),
    12: (-1.0455, 2.9927e-05, -1.0307e-06, 6.7568e-06, 0.0, 0.0, 0.0),
    13: (0.1904, 0.00070344, -6.3825e-06, 7.6152e-06, 0.0, 0.0, 0.0),
    14: (-17.9233, 0.0025715, -7.2224e-05, 4.5466e-06, 4.4278e-08, 0.0, 0.0),
    15: (-11.4508, -0.0003489, -0.00054128, 3.996e-05, 2.2304e-06, 0.0, 0.0),
    16: (-14.0815, -0.022108, 0.00318, -0.00070013, 0.00013569, -9.543e-06, 0.0),
    17: (-51.4387, -0.0042122, -0.0019921, 0.0012032, -0.00030175, 4.1487e-05, -2.3612e-06),
}  # fmt: skip


def rows(d4, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-15.505, 0.65, 1.544),  # 1
        (11.926, 0.1, None),
        (11.015, 0.88, 1.847),
        (17.412, d4, None),
        (0.0, 0.0, None),  # 5
        (7.258, 1.65, 1.497),
        (-56.084, 0.1, None),
        (11.009, 1.27, 1.544),
        (83.793, 2.2, None),
        (-70.326, 0.69, 1.847),  # 10
        (8.932, 0.19, None),
        (9.847, 2.0, 1.535),
        (-10.575, d13, None),
        (-13.457, 2.0, 1.65),
        (-5.548, 0.45, None),  # 15
        (-4.025, 0.6, 1.5348),
        (58.649, d17, None),
        (0.0, 0.21, 1.5168),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
