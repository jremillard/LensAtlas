"""Microscope objective for a close object, 12 elements, -66.52 mm, magnification 1, NA 0.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 10.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-38.162, 0.00021664, -1.95771e-05, 0.0),
    2: (0.297, 0.000177235, 0.0, 0.0),
    3: (51.696, -7.96667e-05, 0.0, 0.0),
    4: (-8.215, 0.000334614, -1.45043e-05, 0.0),
    5: (-2.669, -0.000629227, 0.0, 0.0),
    6: (-2.293, -0.00177915, 0.0, 0.0),
    7: (-13.09, 0.00291976, -9.94891e-05, 3.38774e-06),
    8: (-29.993, 0.00231315, -0.000267174, 8.20378e-06),
    9: (-144.855, -0.0013012, -0.000192446, 0.0),
    10: (-112.335, -0.000438857, 7.19917e-05, 0.0),
    11: (-11.82, -0.00183703, 5.10296e-05, 0.0),
    12: (-992.499, -0.00226937, 0.0, 0.0),
    14: (-992.499, 0.00226937, 0.0, 0.0),
    15: (-11.82, 0.00183703, -5.10296e-05, 0.0),
    16: (-112.335, 0.000438857, -7.19917e-05, 0.0),
    17: (-144.855, 0.0013012, 0.000192446, 0.0),
    18: (-29.993, -0.00231315, 0.000267174, -8.20378e-06),
    19: (-13.09, -0.00291976, 9.94891e-05, -3.38774e-06),
    20: (-2.293, 0.00177915, 0.0, 0.0),
    21: (-2.669, 0.000629227, 0.0, 0.0),
    22: (-8.215, -0.000334614, 1.45043e-05, 0.0),
    23: (51.696, 7.96667e-05, 0.0, 0.0),
    24: (0.297, -0.000177235, 0.0, 0.0),
    25: (-38.162, -0.00021664, 1.95771e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.287, 3.82, 1.53368),  # 1
    (-8.002, 0.24, None),
    (-41.811, 1.65, 1.53368),
    (-5.934, 0.1, None),
    (5.062, 1.71, 1.6349),  # 5
    (2.521, 2.46, None),
    (-5.494, 1.55, 1.53368),
    (-8.447, 0.84, None),
    (-19.714, 1.55, 1.61417),
    (62.109, 0.3, None),  # 10
    (8.611, 1.45, 1.53368),
    (83.241, 0.1, None),
    (0.0, 0.1, None),
    (-83.241, 1.45, 1.53368),
    (-8.611, 0.3, None),  # 15
    (-62.109, 1.55, 1.61417),
    (19.714, 0.84, None),
    (8.447, 1.55, 1.53368),
    (5.494, 2.46, None),
    (-2.521, 1.71, 1.6349),  # 20
    (-5.062, 0.1, None),
    (5.934, 1.65, 1.53368),
    (41.811, 0.24, None),
    (8.002, 3.82, 1.53368),
    (-24.287, 10.0, None),  # 25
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
