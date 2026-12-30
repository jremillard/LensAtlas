"""Endoscope objective, 3 elements, 0.336 mm, f/4.182. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.017  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.21, 1.77066),  # 1
    (0.408, 0.05, None),
    (0.0, 0.03, None),
    (0.0, 0.36, 1.523),
    (0.0, 0.01, None),  # 5
    (0.0, 0.35, 1.88815),
    (-0.374, 0.3, None),
    (2.963, 0.3, 1.51825),
    (0.0, 0.02, 1.50688),
    (0.0, 0.3, 1.6135),  # 10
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
