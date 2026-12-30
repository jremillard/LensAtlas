"""Microscope objective for a close object, 10 elements, 117.54 mm, magnification 0.99, NA 0.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 10.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-971.414, 0.000502632, -1.89989e-05, 7.41491e-08),
    2: (-3.546, -0.000117216, -3.40925e-06, -7.1208e-08),
    3: (-0.82, -0.000368418, 1.23021e-06, -1.91476e-07),
    4: (-2.549, -5.11751e-05, 2.59016e-05, -4.23106e-06),
    5: (-41.834, 0.00116926, 4.04202e-05, 5.90751e-07),
    6: (-10.826, 0.00120017, -0.000167324, 1.00681e-05),
    7: (-323.372, -0.00133721, -7.57104e-05, 0.0),
    8: (-56.057, 0.000562466, 2.318e-05, 0.0),
    9: (-8.574, -0.000431572, 7.85879e-06, 0.0),
    10: (-3367.122, -0.00108162, 0.0, 0.0),
    12: (-1.0, 0.0010139, 0.0, 0.0),
    13: (-34.706, 0.000153163, -3.32586e-05, 0.0),
    14: (-115.47, -0.000335747, -6.40043e-05, -2.43136e-06),
    15: (-3938.246, 0.000376944, 7.29277e-05, -4.82792e-07),
    16: (-8.155, -0.0014539, 0.000119689, -4.23958e-06),
    17: (-54.092, -0.00143817, -4.5651e-05, -9.34587e-07),
    18: (-2.544, -0.000221738, -1.23369e-05, 1.78875e-06),
    19: (-0.962, 0.000590516, -9.40093e-07, 2.83619e-07),
    20: (-3.386, -0.000594157, -2.05054e-05, -1.51161e-07),
    21: (-997.069, -0.00139558, 3.03292e-08, -2.09782e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (56.907, 2.99, 1.53368),  # 1
    (-4.184, 0.89, None),
    (5.571, 2.08, 1.6349),
    (2.582, 1.78, None),
    (-12.567, 1.55, 1.53368),  # 5
    (-9.471, 0.16, None),
    (-81.714, 1.53, 1.61417),
    (16.993, 1.27, None),
    (10.146, 0.89, 1.53368),
    (2551.254, 0.05, None),  # 10
    (0.0, 0.05, None),
    (-2755.354, 0.88, 1.53368),
    (-10.197, 1.27, None),
    (-17.162, 1.52, 1.61417),
    (80.905, 0.16, None),  # 15
    (9.945, 1.51, 1.53368),
    (13.196, 1.78, None),
    (-2.579, 2.1, 1.6349),
    (-5.515, 0.89, None),
    (4.205, 3.01, 1.53368),  # 20
    (-52.429, 9.95, None),  # 21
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
