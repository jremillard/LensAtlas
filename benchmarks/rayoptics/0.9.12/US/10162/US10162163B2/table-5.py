"""Reproduction lens for a close object, 14 elements, 44.12 mm, magnification 0.4, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 59.8554  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 1.08837e-05, -8.31696e-09, 0.0),
    6: (0.0, 1.90152e-05, 5.92495e-09, 0.0),
    13: (0.0, -1.15501e-05, -3.81941e-11, 0.0),
    14: (-0.638, 2.45955e-06, -3.83848e-09, 0.0),
    18: (-4.28, 4.86399e-06, 2.54101e-09, 0.0),
    19: (0.0, -3.26843e-06, 6.66087e-09, 0.0),
    24: (0.0, -2.13531e-05, 0.0, 0.0),
    25: (0.0, -1.70921e-05, 0.0, 0.0),
    26: (-0.167, 3.02664e-05, -6.23547e-09, 0.0),
    27: (0.0, -1.60019e-05, -1.14301e-09, -6.64954e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9187931.29, 16.14, 1.73077),  # 1
    (-171.745, 1.5, None),
    (-577900.449, 13.86, 1.62041),
    (-142.408, 55.61, None),
    (-30.718, 1.5, 1.5836),  # 5
    (83.213, 7.52, None),
    (54.905, 6.71, 1.497),
    (-47.115, 4.78, None),
    (159.227, 4.47, 1.84666),
    (-46.111, 1.5, 1.72047),  # 10
    (42.181, 1.98, None),
    (0.0, -0.5, None),
    (31.466, 6.97, 1.53366),
    (-30.402, 0.1, None),
    (-42.088, 1.5, 1.72047),  # 15
    (35.055, 5.79, 1.618),
    (-162.06, 0.1, None),
    (79.437, 6.27, 1.497),
    (-56.262, 0.47, None),
    (26.495, 5.93, 1.72),  # 20
    (71.583, 1.19, None),
    (79.04, 1.67, 1.58313),
    (17.489, 11.31, None),
    (-939.434, 3.72, 1.53366),
    (-78.289, 10.98, None),  # 25
    (-17.724, 5.0, 1.53366),
    (-160.121, 2.93, None),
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
