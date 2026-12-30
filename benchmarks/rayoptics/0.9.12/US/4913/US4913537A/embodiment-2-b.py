"""Camera lens, 7 elements, 67.5 mm, f/7.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (10.6, 4.61, 1.734),  # 1
    (27.705, 0.59, None),
    (-35.292, 0.8, 1.68893),
    (11.277, 1.54, None),
    (41.741, 1.3, 1.79952),  # 5
    (-21.781, 1.09, None),
    (0.0, 1.0, None),
    (-136.4823, 2.0476, 1.5927),
    (-13.9693, 0.8096, None),
    (-13.1401, 1.0238, 1.83481),  # 10
    (-74.5892, 1.0, None),
    (-136.4823, 2.0476, 1.5927),
    (-13.9693, 0.8096, None),
    (-13.1401, 1.0238, 1.83481),
    (-74.5892, 37.793454, None),  # 15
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
