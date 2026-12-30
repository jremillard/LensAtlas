"""Enlarging lens for printing plates, 7 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (43.438, 9.03, 1.6031),  # 1
    (86.163, 0.323, None),
    (47.66, 5.16, 1.6031),
    (94.984, 0.323, None),
    (31.502, 2.258, 1.5927),  # 5
    (16.622, 3.87, 1.734),
    (19.767, 24.51, None),
    (-19.187, 2.58, 1.7495),
    (-90.487, 5.16, 1.6385),
    (-27.87, 1.613, None),  # 10
    (-92.546, 7.418, 1.757),
    (-36.289, 79.26089, None),  # 12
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
radius, thickness, index = ROWS[5]
out["fa"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)]))
out["f2_over_f1"] = None  # this program cannot calculate it
print(json.dumps(out))
