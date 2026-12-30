"""Camera lens, 8 elements, 100 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-1603.62, 13.5, 1.6935),  # 1
    (-702.33, 0.52, None),
    (104.85, 6.0, 1.5168),
    (54.7, 12.0, None),
    (102.95, 6.0, 1.5168),  # 5
    (51.73, 30.72, None),
    (128.36, 40.0, 1.8061),
    (-297.73, 14.5, None),
    (-233.61, 10.97, 1.7725),
    (-84.12, 8.6, None),  # 10
    (-79.66, 10.65, 1.8052),
    (191.7, 7.0, None),
    (-291.2, 12.0, 1.7725),
    (-85.05, 0.52, None),
    (1349.13, 13.04, 1.6968),  # 15
    (-121.66, 128.810817, None),  # 16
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
print(json.dumps(out))
