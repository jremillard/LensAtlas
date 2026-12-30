"""Reproduction lens for a close object, 12 elements, 11.77 mm, magnification 0.7, NA 0.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.59  # no value depends on it
DISTANCE = 21.873  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-2.427, 6.55778e-06, 0.0, 0.0),
    14: (0.0, 7.74428e-05, 0.0, 0.0),
    15: (-0.579, 0.00011421, 0.0, 0.0),
    16: (0.0, 8.06412e-05, 0.0, 0.0),
    19: (0.0, -2.70276e-06, -2.05877e-06, 0.0),
    20: (0.0, 2.62769e-06, 3.82714e-07, 0.0),
    21: (0.0, -2.3765e-07, 7.47463e-06, 1.06625e-07),
    22: (0.0, 2.84086e-07, -6.58956e-06, 2.26599e-07),
    23: (0.0, -0.00111575, 4.22639e-05, 6.32025e-07),
    24: (0.0, -0.00175257, 4.53363e-05, 4.97358e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.496, 5.0, 1.7552),  # 1
    (-48.147, 0.11, None),
    (-411.922, 2.98, 1.7552),
    (-53.42, 9.2, None),
    (-15.584, 6.21, 1.6398),  # 5
    (88.788, 0.29, None),
    (17.754, 3.67, 1.497),
    (-20.595, 0.57, None),
    (15.281, 2.4, 1.717),
    (-922.547, 0.7, 1.69895),  # 10
    (41.748, 0.77, None),
    (0.0, 0.68, None),
    (-49.176, 0.7, 1.68893),
    (10.388, 0.12, None),
    (10.13, 3.32, 1.497),  # 15
    (-23.138, 0.1, None),
    (0.0, 14.46, 1.84666),
    (0.0, 0.11, None),
    (14.073, 3.02, 1.76182),
    (-25.604, 0.82, None),  # 20
    (-301.832, 0.76, 1.53368),
    (10.732, 4.0, None),
    (-6.048, 0.7, 1.53368),
    (280.562, 1.0, None),
    (0.0, 0.3, 1.5164),  # 25
    (0.0, 1.0, None),  # 26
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
radius, thickness, index = ROWS[20]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
radius, thickness, index = ROWS[22]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)], first=23))
print(json.dumps(out))
