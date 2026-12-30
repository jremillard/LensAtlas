"""Endoscope objective, 4 elements, 1 mm, f/3.837. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3262, 1.883),  # 1
    (0.6693, 0.4464, None),
    (1.9291, 1.3759, 1.64),
    (-1.2433, 0.0858, None),
    (0.0, 0.3433, 1.52287),  # 5
    (0.0, 0.0258, None),
    (0.0, 0.5298, 1.52),
    (0.0, 0.0854, None),
    (2.0799, 0.897, 1.6968),
    (-0.8862, 0.2259, 1.84666),  # 10
    (-5.2775, 0.0858, None),
    (0.0, 0.3433, 1.52287),
    (0.0, 0.5429, None),
    (0.0, 0.8584, 1.51633),
    (0.0, -0.08991649, None),  # 15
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
