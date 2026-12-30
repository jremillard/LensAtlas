"""Telephoto lens, 16 elements, 490 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (239.937, 10.05, 1.59349),  # 1
    (7608.704, 143.66, None),
    (92.48, 11.58, 1.43387),
    (-608.676, 0.07, None),
    (-572.992, 1.85, 1.8061),  # 5
    (110.75, 0.15, None),
    (80.486, 7.96, 1.43387),
    (268.516, 29.41, None),
    (74.048, 3.77, 1.92286),
    (114.076, 0.15, None),  # 10
    (81.966, 2.1, 1.83481),
    (40.684, 10.1, 1.437),
    (211.722, 13.05, None),
    (0.0, 3.76, None),
    (454.394, 1.6, 1.59522),  # 15
    (67.563, 42.53, None),
    (250.115, 1.3, 1.89286),
    (41.548, 4.42, 1.8061),
    (-259.897, 2.39, None),
    (69.73, 4.44, 1.6668),  # 20
    (-54.212, 1.3, 1.59522),
    (42.897, 3.59, None),
    (-112.462, 1.1, 1.7725),
    (66.134, 4.1, None),
    (75.201, 2.95, 1.76182),  # 25
    (-469.229, 31.57, None),
    (64.591, 4.29, 1.66565),
    (519.783, 1.5, 1.92286),
    (117.158, 4.99, None),
    (0.0, 2.2, 1.51633),  # 30
    (0.0, 59.59, None),  # 31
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
