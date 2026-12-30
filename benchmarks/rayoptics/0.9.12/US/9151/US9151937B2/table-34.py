"""Microscope objective for a close object, 13 elements, 6.71 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.34  # no value depends on it
DISTANCE = 16.1619  # of the object

ASPHERES = {  # surface: K, A4
    2: (-3.179, 0.0),
    3: (0.0, 7.36835e-05),
    4: (0.0, -0.000121732),
    5: (-0.072, -0.000181623),
    8: (-6.612, 3.4956e-05),
    16: (-0.579, 0.000135029),
    17: (0.0, 0.000251766),
    18: (0.0, 0.000291305),
    19: (0.0, 6.43367e-05),
    20: (-1.062, 0.000169562),
    21: (0.0, 0.00025893),
    22: (0.0, -0.000419918),
    23: (0.0, -0.000149907),
    24: (0.0, 0.000157977),
    25: (0.0, -0.000467783),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.333, 3.43, 1.84666),  # 1
    (-17.121, 0.96, None),
    (-13.803, 0.88, 1.58364),
    (13.612, 0.11, None),
    (11.2, 3.75, 1.497),  # 5
    (-27.595, 0.1, None),
    (15.356, 3.57, 1.497),
    (-16.003, 0.1, None),
    (17.504, 2.87, 1.618),
    (-11.81, 0.7, 1.72047),  # 10
    (8.524, 0.97, None),
    (0.0, 0.56, None),
    (-53.831, 0.7, 1.72047),
    (6.85, 2.02, 1.618),
    (23.795, 2.48, None),  # 15
    (16.577, 4.5, 1.497),
    (-46.561, 1.38, None),
    (20.918, 2.44, 1.497),
    (198.692, 2.3, None),
    (15.525, 2.93, 1.6349),  # 20
    (-50.829, 5.23, None),
    (-9.522, 0.71, 1.53368),
    (17.577, 1.58, None),
    (-21.349, 0.92, 1.53368),
    (27.363, 0.66, None),  # 25
    (0.0, 0.38, 1.5164),
    (0.0, 0.3, None),  # 27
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[9]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[21]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
print(json.dumps(out))
