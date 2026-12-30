"""Telephoto lens, 12 elements, 300 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (86.285, 12.67, 1.43387),  # 1
    (-300.841, 0.3, None),
    (77.245, 9.41, 1.497),
    (1174.462, 1.6, None),
    (-515.938, 3.7, 1.72047),  # 5
    (154.16, 40.0, None),
    (218.479, 6.3, 1.80518),
    (-67.389, 3.5, 1.6779),
    (51.474, 6.17, None),
    (-119.627, 2.4, 1.7725),  # 10
    (106.859, 6.0, None),
    (161.676, 5.3, 1.51633),
    (-92.658, 0.1, None),
    (59.518, 8.0, 1.51454),
    (-48.475, 2.2, 1.80518),  # 15
    (-133.104, 8.23, None),
    (788.061, 3.8, 1.51633),
    (-76.596, 7.32, None),
    (-68.399, 2.1, 1.757),
    (68.857, 18.25, None),  # 20
    (77.137, 3.4, 1.80518),
    (204.62, 89.280335, None),  # 22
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
