"""Fisheye lens, 10 elements, 2.91 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.15  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (35.849, 1.8, 1.51633),  # 1
    (16.16, 4.04, None),
    (24.213, 1.2, 1.7725),
    (10.957, 3.28, None),
    (17.758, 1.0, 1.7725),  # 5
    (8.0, 4.22, None),
    (292.6, 6.59, 1.69895),
    (-8.58, 1.18, 1.72916),
    (9.68, 0.93, None),
    (24.33, 7.14, 1.7552),  # 10
    (-24.33, 8.22, None),
    (517.0, 1.02, 1.84666),
    (10.248, 3.87, 1.72916),
    (-19.92, 0.1, None),
    (26.416, 3.61, 1.48749),  # 15
    (-26.416, 1.49, None),
    (14.0, 3.46, 1.48749),
    (-298.345, 8.85, None),
    (0.0, 1.75, 1.51633),
    (0.0, -0.005946, None),  # 20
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[17:-1])
print(json.dumps(out))
