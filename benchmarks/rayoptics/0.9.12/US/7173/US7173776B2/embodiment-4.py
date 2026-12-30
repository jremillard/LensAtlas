"""Fisheye lens, 10 elements, 2.8 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.14  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.807, 1.8, 1.51633),  # 1
    (14.967, 4.06, None),
    (21.174, 1.2, 1.7725),
    (9.752, 3.63, None),
    (19.668, 1.0, 1.7725),  # 5
    (7.861, 3.58, None),
    (-8095.035, 6.16, 1.69895),
    (-9.157, 1.0, 1.72916),
    (9.229, 0.96, None),
    (24.214, 5.63, 1.7552),  # 10
    (-17.585, 7.72, None),
    (-211.945, 2.44, 1.84666),
    (10.159, 4.07, 1.72916),
    (-16.837, 0.1, None),
    (29.479, 3.35, 1.48749),  # 15
    (-29.18, 0.13, None),
    (14.436, 3.68, 1.48749),
    (-106.24, 8.85, None),
    (0.0, 1.75, 1.51633),
    (0.0, -0.006382, None),  # 20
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
