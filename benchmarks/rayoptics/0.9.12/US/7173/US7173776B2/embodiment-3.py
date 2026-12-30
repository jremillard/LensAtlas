"""Fisheye lens, 10 elements, 2.85 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.14  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (31.31, 1.8, 1.51633),  # 1
    (15.526, 4.02, None),
    (22.415, 1.2, 1.7725),
    (10.053, 3.61, None),
    (19.896, 1.0, 1.7725),  # 5
    (7.774, 3.5, None),
    (144.158, 6.19, 1.69895),
    (-8.933, 1.01, 1.72916),
    (9.121, 0.89, None),
    (21.24, 5.66, 1.7552),  # 10
    (-21.24, 7.66, None),
    (-195.23, 2.44, 1.84666),
    (10.609, 3.98, 1.72916),
    (-17.468, 0.1, None),
    (27.07, 3.35, 1.48749),  # 15
    (-27.07, 0.14, None),
    (13.117, 3.68, 1.48749),
    (-962.47, 8.95, None),
    (0.0, 1.75, 1.51633),
    (0.0, -0.0022, None),  # 20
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
