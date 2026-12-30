"""Microscope objective for a close object, 13 elements, 10.15 mm, magnification 2.04, NA 0.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.51  # no value depends on it
DISTANCE = 3.9975  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-10.0, 5.0, 2.001),  # 1
    (14.403, 4.74, 1.90366),
    (-10.848, 0.13, None),
    (19.239, 3.06, 1.84666),
    (-35.634, 2.85, None),  # 5
    (11.706, 2.97, 1.497),
    (-23.462, 1.87, 1.72916),
    (-10.0, 0.5, 1.76182),
    (8.807, 2.18, None),
    (0.0, 0.1, None),  # 10
    (160.537, 0.5, 1.84666),
    (7.0, 2.91, 1.6516),
    (-17.489, 0.1, None),
    (6.83, 3.73, 1.497),
    (-12.198, 0.82, None),  # 15
    (-8.988, 2.29, 1.72825),
    (8.015, 2.84, None),
    (30.017, 3.0, 1.84666),
    (-9.829, 4.23, None),
    (-6.731, 0.5, 1.43875),  # 20
    (7.361, 0.72, None),
    (7.764, 5.0, 2.001),
    (17.906, 4.14, None),
    (0.0, 0.38, 1.5164),
    (0.0, 0.45, None),  # 25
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
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
radius, thickness, index = ROWS[1]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)]))
radius, thickness, index = ROWS[3]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)]))
radius, thickness, index = ROWS[5]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)]))
radius, thickness, index = ROWS[6]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)]))
radius, thickness, index = ROWS[7]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)]))
radius, thickness, index = ROWS[10]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)]))
radius, thickness, index = ROWS[11]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)]))
radius, thickness, index = ROWS[13]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)]))
radius, thickness, index = ROWS[15]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)]))
radius, thickness, index = ROWS[17]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)]))
radius, thickness, index = ROWS[19]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)]))
radius, thickness, index = ROWS[21]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)]))
print(json.dumps(out))
