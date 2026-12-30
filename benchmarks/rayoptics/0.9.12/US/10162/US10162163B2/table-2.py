"""Reproduction lens for a close object, 14 elements, 44.32 mm, magnification 0.43, NA 0.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 60.1468  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 2.75959e-06, -2.04244e-09, 0.0),
    6: (-4.08, 1.32287e-05, -1.86495e-09, 0.0),
    13: (0.0, -5.34344e-06, 6.00899e-09, 0.0),
    14: (0.114, 1.07687e-05, 1.85906e-09, 0.0),
    18: (-1.062, 3.56994e-06, -1.2292e-09, 0.0),
    19: (-16.18, -4.68878e-06, 1.3874e-08, 0.0),
    24: (4.377, -2.82666e-05, 0.0, 0.0),
    25: (0.0, -1.92952e-05, 0.0, 0.0),
    26: (0.41, 9.98299e-06, 6.95543e-09, 0.0),
    27: (0.0, -2.11662e-05, 1.18435e-08, -5.36504e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (377.433, 16.86, 1.91082),  # 1
    (-237.98, 2.98, None),
    (-1694.134, 9.85, 1.91082),
    (-202.477, 39.72, None),
    (-42.627, 1.5, 1.5836),  # 5
    (45.039, 7.96, None),
    (43.331, 9.99, 1.497),
    (-56.813, 17.24, None),
    (-361.698, 4.32, 1.84666),
    (-33.358, 1.5, 1.72047),  # 10
    (52.546, 1.73, None),
    (0.0, -1.44, None),
    (29.222, 6.56, 1.53366),
    (-29.001, 0.14, None),
    (-35.383, 1.5, 1.72047),  # 15
    (43.11, 5.04, 1.618),
    (-105.508, 3.04, None),
    (46.444, 6.28, 1.497),
    (-95.376, 0.66, None),
    (26.957, 5.94, 1.72),  # 20
    (74.146, 1.26, None),
    (80.705, 1.67, 1.58313),
    (17.871, 11.59, None),
    (-54.446, 4.5, 1.53366),
    (-35.275, 10.96, None),  # 25
    (-23.921, 5.0, 1.53366),
    (189.88, 2.65, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.7, None),  # 29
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
radius, thickness, index = ROWS[25]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[26][0], 0.0, None)], first=26))
print(json.dumps(out))
