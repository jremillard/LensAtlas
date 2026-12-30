"""Zoom lens, 16 elements, 392.57 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (275.455, 12.15, 1.5927),  # 1
    (-2990.76, 94.23, None),
    (118.629, 18.03, 1.43387),
    (-331.589, 0.3, None),
    (-329.717, 3.0, 1.738),  # 5
    (-2359.332, 24.17, None),
    (81.386, 2.5, 1.673),
    (52.525, 0.3, None),
    (52.766, 13.22, 1.43387),
    (244.78, 5.0, None),  # 10
    (-1220.778, 2.0, 1.95375),
    (70.704, 6.83, 1.92286),
    (106.492, 32.06, None),
    (0.0, 30.0, None),
    (149.955, 5.5, 1.43387),  # 15
    (-147.253, 7.98, None),
    (97.022, 2.05, 1.92286),
    (40.2, 9.95, 1.51742),
    (-257.701, 15.0, None),
    (105.504, 8.13, 1.72047),  # 20
    (-39.675, 2.0, 1.6779),
    (36.265, 7.47, None),
    (-56.533, 1.63, 1.76385),
    (180.389, 3.2, None),
    (257.484, 6.09, 1.85478),  # 25
    (-54.211, 1.91, 1.43875),
    (175.219, 0.15, None),
    (58.785, 5.74, 1.60342),
    (-1596.947, 2.0, None),
    (0.0, 2.2, 1.51633),  # 30
    (0.0, 57.2, None),  # 31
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
