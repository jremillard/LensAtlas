"""Reading lens for a color scanner, 8 elements, 68.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 144.031  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.0, 1.54608),  # 1
    (91.43, 0.5, None),
    (34.12, 2.8, 1.51818),
    (13.44, 2.12, None),
    (30.9, 7.47, 1.71615),  # 5
    (227.96, 8.66, None),
    (59.63, 2.71, 1.6254),
    (17.25, 7.97, 1.49845),
    (-17.25, 4.44, None),
    (28.88, 2.84, 1.61672),  # 10
    (19.78, 4.54, None),
    (-17.28, 1.11, 1.55099),
    (69.77, 3.3, 1.74794),
    (-37.07, 105.7818, None),  # 14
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
