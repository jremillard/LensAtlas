"""Reproduction lens, 8 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (48.639, 7.216, 1.6516),  # 1
    (91.418, 0.656, None),
    (48.988, 7.216, 1.6516),
    (81.826, 0.656, None),
    (37.383, 6.56, 1.6516),  # 5
    (63.002, 0.787, None),
    (38.089, 2.624, 1.834),
    (20.538, 24.272, None),
    (-16.893, 2.624, 1.74),
    (-58.531, 5.248, 1.67),  # 10
    (-28.444, 0.328, None),
    (-52.325, 5.248, 1.6935),
    (-29.557, 0.328, None),
    (-76.464, 6.56, 1.6935),
    (-43.464, 55.055885, None),  # 15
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
