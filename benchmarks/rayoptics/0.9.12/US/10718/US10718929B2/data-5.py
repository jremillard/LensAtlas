"""Telephoto lens, 17 elements, 784 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (240.726, 12.89, 1.618),  # 1
    (0.0, 138.98, None),
    (114.535, 12.87, 1.43387),
    (-359.087, 0.18, None),
    (-332.929, 1.5, 1.8061),  # 5
    (117.7, 0.64, None),
    (87.931, 10.17, 1.43387),
    (505.314, 44.59, None),
    (82.41, 4.12, 1.89286),
    (139.657, 0.15, None),  # 10
    (102.973, 2.0, 1.7725),
    (44.474, 10.25, 1.43387),
    (164.169, 10.67, None),
    (0.0, 3.94, None),
    (2771.562, 1.5, 1.60311),  # 15
    (81.493, 45.55, None),
    (135.371, 1.2, 1.89286),
    (36.458, 7.13, 1.6398),
    (-142.839, 3.59, None),
    (92.151, 4.92, 1.76182),  # 20
    (-64.477, 1.2, 1.72916),
    (44.366, 4.67, None),
    (-78.668, 1.2, 1.76385),
    (401.999, 2.82, None),
    (54.724, 4.09, 1.6727),  # 25
    (-248.815, 66.28, None),
    (-46.725, 1.2, 1.43875),
    (39.037, 8.98, 1.59551),
    (-31.547, 1.3, 1.92286),
    (-78.51, 8.46, None),  # 30
    (0.0, 2.2, 1.51633),
    (0.0, 66.02, None),  # 32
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[29:-1])
print(json.dumps(out))
