"""Endoscope objective, 4 elements, 1 mm, f/3.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.329, 1.883),  # 1
    (0.5795, 0.3629, None),
    (2.8246, 1.0822, 1.72915),
    (-1.059, 0.0866, None),
    (0.0, 0.3463, 1.52287),  # 5
    (0.0, 0.026, None),
    (0.0, 0.5368, 1.52),
    (0.0, 0.8715, None),
    (2.8312, 0.8225, 1.6968),
    (-1.0375, 0.2071, 1.84666),  # 10
    (-2.6812, 0.0866, None),
    (0.0, 0.3463, 1.52287),
    (0.0, 0.3154, None),
    (0.0, 0.8658, 1.51633),
    (0.0, -0.087798, None),  # 15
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
