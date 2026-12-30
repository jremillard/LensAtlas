"""Miniature camera lens, 9 elements, 7.353 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.903833, 1.730627e-05, -1.001672e-07, 3.243862e-10, -2.879641e-13),
    2: (-0.6284402, -2.971559e-05, -3.967353e-07, -1.574672e-09, -1.545706e-11),
    3: (-0.1060348, -3.479391e-05, 5.752757e-07, -4.24389e-09, 2.231149e-11),
    4: (-0.5108237, 6.552243e-05, -1.49439e-07, 5.958865e-10, 1.613342e-12),
    5: (-0.2671403, 3.704974e-05, -5.145991e-08, -1.654385e-09, 2.488785e-12),
    6: (39.24666, -8.231106e-06, -1.970678e-07, 8.403642e-10, 1.872257e-12),
    8: (-4.409373, -0.0001719753, -1.126433e-06, -2.638073e-08, 4.432152e-10),
    9: (-0.5023494, -0.0007265707, 2.790998e-06, -6.607737e-08, 4.919844e-10),
    10: (-0.7476458, -0.0002044166, 1.251767e-06, 1.124577e-08, -2.167425e-10),
    11: (0.0402021, -0.0002052647, 1.087788e-06, 4.670362e-08, -6.646516e-10),
    12: (-20.98997, -8.231208e-05, -2.301963e-07, -6.810348e-09, -3.517111e-10),
    13: (16.0636, 9.706853e-05, 4.684983e-06, -3.103645e-08, -5.300518e-10),
    14: (-6.602454, -3.92e-05, 8.821735e-07, 1.703334e-08, -4.963404e-11),
    15: (-33.51592, -0.0006044105, 2.425457e-06, -6.16851e-09, 6.724603e-10),
    16: (0.1864447, -0.001458535, 5.757181e-06, 3.246285e-08, -1.073703e-10),
    17: (-9.214718, -0.0007126849, -4.195083e-06, 1.068011e-07, -4.485247e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.9075617, 3.214, 1.544),  # 1
    (6.925415043, 18.126, None),
    (-15.28352775, 10.0, 1.544),
    (-12.92832646, 1.097, None),
    (15.06441645, 6.171, 1.544),  # 5
    (-94.85564658, 0.373, None),
    (0.0, 3.967, None),
    (13.2312653, 1.426, 1.661),
    (6.536072626, 1.261, None),
    (11.72773733, 7.05, 1.544),  # 10
    (-15.11697129, 0.05, None),
    (-20.33731539, 1.378, 1.661),
    (36.85459385, 0.967, None),
    (11.66567627, 3.829, 1.544),
    (24.53000752, 1.116, None),  # 15
    (11.07671935, 2.218, 1.544),
    (15.94484917, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 2.065, None),
    (0.0, -0.009, None),  # 20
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
