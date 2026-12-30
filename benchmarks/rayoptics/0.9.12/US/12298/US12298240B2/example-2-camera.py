"""Camera lens for looking at the measured surface, F/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-7.282, 5.655, 1.8467),  # 1
    (-8.416, 0.2, None),
    (-16.951, 4.653, 1.7995),
    (-13.783, 0.2, None),
    (-61.743, 4.252, 1.834),  # 5
    (-28.714, 0.2, None),
    (104.609, 4.19, 1.834),
    (-119.381, 5.0, None),
    (0.0, 5.0, None),
    (0.0, 25.0, None),  # 10
    (61.579, 3.342, 1.5163),
    (-32.022, 3.293, None),
    (20.18, 4.666, 1.5163),
    (178.183, 0.208, None),
    (9.724, 3.515, 1.5163),  # 15
    (13.676, 10.13, None),  # 16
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["fB"] = None  # this program cannot calculate it
print(json.dumps(out))
