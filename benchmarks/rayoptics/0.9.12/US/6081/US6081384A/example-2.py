"""Reading lens for a color scanner, 8 elements, 69.94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 147.214  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (40.2, 3.2, 1.51818),  # 1
    (13.43, 1.92, None),
    (29.6, 5.09, 1.71615),
    (145.83, 9.38, None),
    (0.0, 2.0, 1.54608),  # 5
    (140.02, 1.0, None),
    (54.4, 1.95, 1.6254),
    (17.24, 7.55, 1.49845),
    (-17.24, 4.61, None),
    (24.95, 2.48, 1.61672),  # 10
    (17.42, 5.62, None),
    (-17.56, 1.36, 1.55099),
    (35.55, 3.3, 1.74794),
    (-39.27, 103.654, None),  # 14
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
