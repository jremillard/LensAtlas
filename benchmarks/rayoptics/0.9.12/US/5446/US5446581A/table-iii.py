"""Wide-angle infrared lens with a cold stop, f = 6 mm, F/1, field 120 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-513.31095, 2.5, 4.02461),  # 1
    (107.1153, 45.0, None),
    (49.13908, 2.5, 4.02461),
    (36.94364, 5.0, None),
    (252.05523, 4.5, 3.425406),  # 5
    (-141.8703, 50.0, None),
    (-117.37876, 3.5, 3.425406),
    (-68.33107, 1.0, None),
    (19.50573, 3.5, 3.425406),
    (24.59003, 5.0, None),  # 10
    (0.0, 10.699595, None),  # 11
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
