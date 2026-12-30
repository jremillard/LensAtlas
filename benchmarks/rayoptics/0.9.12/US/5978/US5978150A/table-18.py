"""Zoom lens, 16 elements, 20.676 mm, f/3.5 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d16, d21
    1: (4.54497, 64.64386, 2.43229, 3.15047, 18.79476),
    2: (31.92859, 7.82052, 31.87202, 9.27069, 12.67454),
}


def rows(d5, d10, d15, d16, d21):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (106.7959, 2.0, 1.804581),  # 1
        (52.62, 7.5, 1.61272),
        (-863.5284, 0.3, None),
        (49.8381, 5.0, 1.61272),
        (135.6045, d5, None),  # 5
        (79.4647, 1.8, 1.7335),
        (24.6165, 6.8, None),
        (-67.4478, 1.5, 1.7335),
        (27.607, 4.5, 1.860741),
        (99.676, d10, None),  # 10
        (241.5064, 5.0, 1.49782),
        (-29.86, 2.0, 1.804581),
        (-49.3631, 0.3, None),
        (54.6371, 3.6, 1.518601),
        (-113.6091, d15, None),  # 15
        (0.0, d16, None),
        (181.9856, 1.5, 1.620409),
        (47.3957, 3.0, None),
        (-22.8011, 1.5, 1.6172),
        (23.897, 3.6, 1.804581),  # 20
        (164.2025, d21, None),
        (2769.5356, 3.5, 1.76684),
        (-37.7169, 0.3, None),
        (207.17, 5.0, 1.49782),
        (-25.666, 1.3, 1.804581),  # 25
        (-84.0862, 0.3, None),
        (57.6312, 4.0, 1.49782),
        (-252.313, 51.2448, None),  # 28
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
