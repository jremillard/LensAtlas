"""Endoscope objective with a variable direction of view, 5 elements, 1 mm, f/4.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.852, 0.126, 1.806098),  # 1
    (0.616, 0.149, None),
    (0.0, 0.316, 2.0033),
    (0.0, 0.316, 2.0033),
    (0.0, 0.063, None),  # 5
    (0.0, 0.41, 2.0033),
    (0.0, 0.316, 2.0033),
    (0.0, 0.076, None),
    (0.0, 0.019, None),
    (0.0, 0.379, 2.0033),  # 10
    (0.0, 0.379, 2.0033),
    (0.0, 0.082, None),
    (-2.751, 0.253, 1.806098),
    (-1.547, 0.019, None),
    (2.321, 0.316, 1.882997),  # 15
    (-5.742, 0.237, None),
    (2.179, 0.158, 1.84666),
    (0.804, 0.442, 1.496999),
    (0.0, 1.313, None),
    (0.0, 0.253, 1.51633),  # 20
    (0.0, 0.221, 1.6135),  # 21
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
