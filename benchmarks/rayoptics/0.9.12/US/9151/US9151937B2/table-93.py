"""Microscope objective for a close object, 13 elements, 9.83 mm, magnification 2.04, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.49  # no value depends on it
DISTANCE = 4.0077  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-10.032, 4.92, 2.001),  # 1
    (19.088, 3.27, 1.90366),
    (-9.704, 0.1, None),
    (14.3, 2.59, 1.84666),
    (-95.704, 3.79, None),  # 5
    (13.188, 2.7, 1.497),
    (-11.814, 1.46, 1.72916),
    (-10.0, 0.5, 1.76182),
    (9.651, 1.97, None),
    (0.0, 0.1, None),  # 10
    (57.75, 0.5, 1.84666),
    (7.886, 2.63, 1.6516),
    (-15.437, 0.1, None),
    (6.898, 3.22, 1.497),
    (-12.109, 0.76, None),  # 15
    (-9.386, 5.0, 1.64394),
    (6.269, 4.13, None),
    (19.105, 2.59, 1.96066),
    (-12.4, 1.79, None),
    (-9.554, 0.5, 1.43875),  # 20
    (6.985, 0.72, None),
    (7.392, 5.0, 2.001),
    (8.938, 4.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 0.35, None),  # 25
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
