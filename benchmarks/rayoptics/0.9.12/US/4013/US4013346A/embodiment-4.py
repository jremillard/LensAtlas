"""Reproduction lens, 8 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (63.528, 6.74, 1.64),  # 1
    (148.306, 0.674, None),
    (45.92, 7.414, 1.64),
    (100.742, 0.674, None),
    (33.882, 7.414, 1.5927),  # 5
    (65.844, 2.696, 1.8052),
    (48.492, 0.337, None),
    (37.885, 2.696, 1.7618),
    (18.381, 24.938, None),
    (-18.085, 2.696, 1.7618),  # 10
    (-30.695, 0.337, None),
    (-43.975, 7.414, 1.6779),
    (-25.074, 0.202, None),
    (-86.225, 7.414, 1.6779),
    (-43.268, 46.070256, None),  # 15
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
