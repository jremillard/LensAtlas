"""Endoscope objective, 3 elements, 0.6629 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.033  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.19, 1.7692),  # 1
    (0.47, 0.284, None),
    (0.0, 0.19, 1.51633),
    (0.0, 0.07, None),
    (0.98, 0.7, 1.69895),  # 5
    (-0.98, 0.15, None),
    (0.0, 0.75, 1.514),
    (0.0, 0.475, None),
    (1.43, 0.78, 1.883),
    (0.0, 0.2, 1.61272),  # 10
    (0.0, -0.009941004, None),  # 11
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
