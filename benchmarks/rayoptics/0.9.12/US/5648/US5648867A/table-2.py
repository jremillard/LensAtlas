"""Lens for photo printers that turns the picture, 57 mm, F/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 484.3  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (80.08, 7.0, 1.694),  # 1
    (-116.55, 3.1, 1.5421),
    (29.314, 6.7, None),
    (0.0, 2.7, 1.5749),
    (59.47, 13.3, None),  # 5
    (1112.0, 2.2, 1.5749),
    (40.0, 5.5, 1.6167),
    (-112.14, 11.0, None),
    (0.0, 44.0, 1.7343),
    (0.0, 0.0, None),  # 10
    (0.0, 44.0, 1.7343),
    (0.0, 11.0, None),
    (84.58, 5.5, 1.4879),
    (-59.47, 2.7, 1.6167),
    (88.76, 2.5, None),  # 15
    (-264.0, 4.5, 1.5749),
    (-59.47, 0.5, None),
    (112.89, 5.5, 1.4879),
    (-112.89, 4.0, None),
    (0.0, 78.65, 1.6241),  # 20
    (0.0, 64.7, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
