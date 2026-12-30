"""Reading lens for a color scanner, 8 elements, 69.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 149.194  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (38.42, 3.2, 1.51818),  # 1
    (13.07, 2.21, None),
    (26.55, 6.5, 1.71615),
    (100.24, 9.12, None),
    (62.1, 2.71, 1.6254),  # 5
    (16.74, 7.25, 1.49845),
    (-16.74, 0.3, None),
    (0.0, 2.0, 1.54608),
    (146.61, 2.8, None),
    (21.74, 1.85, 1.61672),  # 10
    (16.41, 6.28, None),
    (-16.53, 1.36, 1.55099),
    (37.18, 3.5, 1.74794),
    (-35.61, 101.6098, None),  # 14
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
