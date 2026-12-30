"""Reading lens for a color scanner, 8 elements, 68.74 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 140.849  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (1000.0, 2.0, 1.54608),  # 1
    (62.93, 2.0, None),
    (40.0, 1.5, 1.51818),
    (13.9, 2.69, None),
    (29.23, 6.0, 1.71615),  # 5
    (2297.58, 9.72, None),
    (79.33, 2.01, 1.6254),
    (17.31, 7.55, 1.49845),
    (-17.31, 2.75, None),
    (23.51, 3.46, 1.61672),  # 10
    (17.45, 3.0, None),
    (-17.57, 1.36, 1.512),
    (28.08, 3.5, 1.57098),
    (-32.94, 111.7434, None),  # 14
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
