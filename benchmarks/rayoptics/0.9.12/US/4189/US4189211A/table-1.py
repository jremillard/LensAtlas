"""Wide angle telecentric projection lens, 6 elements, 53.3 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 2470.4  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (106.07, 10.0, 1.6031),  # 1
    (37.06, 12.0, 1.68893),
    (59.76, 73.86, None),
    (0.0, 25.54, None),
    (-23.53, 10.6, 1.68893),  # 5
    (-211.36, 1.11, None),
    (-85.05, 8.5, 1.62014),
    (-32.75, 0.5, None),
    (346.78, 11.8, 1.62014),
    (-66.97, 0.5, None),  # 10
    (119.38, 9.9, 1.52054),
    (-228.92, 5.0, None),
    (0.0, 100.0, 1.45846),
    (0.0, 4.93, None),
    (0.0, 12.5, 1.45846),  # 15
    (0.0, 0.0, None),  # 16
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
