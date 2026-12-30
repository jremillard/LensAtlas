"""Fisheye lens, 11 elements, 1 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (13.705, 1.29, 1.78192),  # 1
    (4.879, 2.11, None),
    (8.257, 0.59, 1.78479),
    (3.907, 2.35, None),
    (-16.035, 0.53, 1.72813),  # 5
    (4.429, 2.13, None),
    (7.654, 1.82, 1.77137),
    (-14.189, 0.08, None),
    (12.286, 0.43, 1.58108),
    (4.274, 2.9, None),  # 10
    (5.081, 0.78, 1.51565),
    (3.146, 0.23, None),
    (5.219, 0.95, 1.58103),
    (-19.805, 0.76, None),
    (0.0, 1.35, None),  # 15
    (6.35, 1.22, 1.60835),
    (-5.254, 0.04, None),
    (-9.325, 0.32, 1.83504),
    (4.554, 0.25, None),
    (12.709, 1.14, 1.68388),  # 20
    (-8.445, 0.04, None),
    (4.413, 1.09, 1.68642),
    (167.973, 0.0, None),
    (0.0, 1.12, 1.5168),
    (0.0, 2.889761, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[22:-1])
print(json.dumps(out))
