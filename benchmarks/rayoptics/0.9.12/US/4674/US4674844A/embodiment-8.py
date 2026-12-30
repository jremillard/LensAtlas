"""Endoscope objective, 5 elements, 1 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.6673, 0.3333, 1.883),  # 1
    (0.864, 0.5867, None),
    (0.0, 0.6667, 1.53172),
    (0.0, 0.5333, None),
    (2.6013, 0.9533, 1.741),  # 5
    (-2.6013, 0.0667, None),
    (0.0, 0.0667, None),
    (1.7973, 0.7, 1.51633),
    (-0.964, 0.3333, 1.80518),
    (-1.558, 0.4667, None),  # 10
    (-0.8967, 0.3333, 1.76182),
    (-1.7693, 0.42, None),
    (0.0, 0.6667, 1.51633),
    (0.0, -0.05455105, None),  # 14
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
