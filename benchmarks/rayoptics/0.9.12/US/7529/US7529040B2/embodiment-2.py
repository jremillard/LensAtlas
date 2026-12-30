"""Projection lens, 9 elements, 69 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (489.067, 7.5, 1.744),  # 1
    (76.083, 17.565, None),
    (-65.74, 7.5, 1.7552),
    (166.123, 4.232, None),
    (-1167.668, 24.0, 1.7552),  # 5
    (-95.446, 0.992, None),
    (191.825, 23.0, 1.6584),
    (-101.162, 132.991, None),
    (0.0, 19.359, None),
    (-79.551, 24.881, 1.6727),  # 10
    (92.129, 7.145, None),
    (107.711, 13.349, 1.6584),
    (-108.508, 25.694, None),
    (448.856, 6.0, 1.6204),
    (56.51, 17.0, 1.497),  # 15
    (-133.601, 0.2, None),
    (107.738, 9.199, 1.497),
    (-409.37, 17.0, None),
    (0.0, 116.5, 1.5168),
    (0.0, 3.0, 1.5085),  # 20
    (0.0, 0.3237614, None),  # 21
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
