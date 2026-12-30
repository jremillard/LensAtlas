"""Reading lens for a color scanner, 7 elements, 69.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 146.971  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (40.29, 3.2, 1.51818),  # 1
    (13.4, 2.18, None),
    (26.61, 6.0, 1.71615),
    (79.12, 11.3, None),
    (68.38, 2.01, 1.6254),  # 5
    (17.36, 7.55, 1.49845),
    (-17.36, 3.5, None),
    (29.5, 3.44, 1.61672),
    (20.54, 5.12, None),
    (-17.25, 1.36, 1.55098),  # 10
    (57.85, 3.3, 1.74794),
    (-38.1, 104.0805, None),  # 12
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
