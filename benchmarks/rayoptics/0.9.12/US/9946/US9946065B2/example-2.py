"""Zoom lens, 15 elements, 392.56 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (190.96, 17.38, 1.69895),  # 1
    (-1492.233, 31.98, None),
    (105.767, 23.0, 1.43387),
    (-356.27, 0.56, None),
    (-347.207, 3.8, 1.84663),  # 5
    (171.051, 10.0, None),
    (84.012, 13.51, 1.43387),
    (851.312, 1.0, None),
    (80.569, 6.0, 1.48749),
    (50.449, 25.36, None),  # 10
    (-665.467, 6.73, 1.92286),
    (-79.718, 2.6, 1.86162),
    (111.114, 67.19, None),
    (0.0, 9.99, None),
    (62.348, 5.7, 1.74907),  # 15
    (-1399.449, 2.05, 1.82713),
    (622.463, 10.18, None),
    (89.922, 2.95, 1.89579),
    (-2748.718, 1.71, 1.6695),
    (44.216, 3.84, None),  # 20
    (-195.875, 1.63, 1.90143),
    (61.833, 10.63, None),
    (80.848, 5.06, 1.56201),
    (-383.086, 20.0, None),
    (109.336, 9.34, 1.74606),  # 25
    (-55.686, 1.91, 1.90273),
    (-368.285, 8.97, None),
    (0.0, 2.2, 1.51633),
    (0.0, 64.0, None),  # 29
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[26:-1])
print(json.dumps(out))
