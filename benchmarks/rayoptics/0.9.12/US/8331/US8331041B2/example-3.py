"""Endoscope objective that looks backwards, 7 elements, 0.57 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.028  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.079, 0.5, 1.883),  # 1
    (1.425, 0.66, None),
    (6.765, 0.36, 1.816),
    (0.729, 1.19, None),
    (0.0, 0.03, None),  # 5
    (0.0, 0.37, None),
    (0.0, 1.32, 1.883),
    (-2.28, 0.04, None),
    (0.0, 0.62, 1.7725),
    (-2.211, 0.32, 1.84666),  # 10
    (-3.127, 0.04, None),
    (0.0, 0.3, 1.518),
    (0.0, 0.04, None),
    (3.968, 1.33, 1.7725),
    (-1.273, 0.28, 1.92286),  # 15
    (10.721, 0.57, None),
    (0.0, 0.03, None),
    (0.0, 0.75, 1.51633),
    (0.0, 0.01, 1.51),
    (0.0, 0.4, 1.61061),  # 20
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
out["bf"] = focus(lens)
print(json.dumps(out))
