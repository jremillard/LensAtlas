"""Microscope objective for a close object, 12 elements, 9.31 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.47  # no value depends on it
DISTANCE = 20.9986  # of the object

ASPHERES = {  # surface: K, A4
    2: (-2.652, 0.0),
    3: (0.0, -1.4766e-05),
    4: (0.0, -0.00010018),
    5: (-0.298, -0.000123946),
    8: (-4.494, 1.28557e-05),
    16: (-0.579, 0.000196708),
    17: (0.0, 0.000164979),
    18: (0.0, 0.000223578),
    19: (0.0, 0.000134637),
    20: (-3.507, 0.000322843),
    21: (0.0, 0.000361442),
    22: (0.0, -0.000563782),
    23: (0.0, -0.00115728),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (49.656, 3.69, 1.84666),  # 1
    (-17.011, 0.3, None),
    (-16.943, 0.7, 1.58364),
    (15.231, 0.3, None),
    (12.554, 5.18, 1.497),  # 5
    (-22.778, 0.1, None),
    (19.262, 4.38, 1.497),
    (-14.96, 0.3, None),
    (23.487, 2.73, 1.618),
    (-17.685, 0.7, 1.72047),  # 10
    (9.522, 1.44, None),
    (0.0, 0.85, None),
    (-38.91, 0.7, 1.72047),
    (6.507, 2.02, 1.618),
    (13.505, 1.43, None),  # 15
    (14.532, 8.57, 1.497),
    (57.509, 0.41, None),
    (13.489, 4.45, 1.497),
    (-401.83, 1.74, None),
    (15.589, 3.51, 1.6349),  # 20
    (-58.753, 4.86, None),
    (-7.832, 1.58, 1.53368),
    (15.936, 2.94, None),
    (0.0, 0.38, 1.5164),
    (0.0, 0.3, None),  # 25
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
print(json.dumps(out))
