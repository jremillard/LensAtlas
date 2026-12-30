"""Endoscope objective, 7 elements, 1 mm, f/6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0989, 1.883),  # 1
    (0.3198, 0.1369, None),
    (0.7682, 0.0989, 1.72825),
    (11.9171, 0.0198, None),
    (0.0, 0.0989, 1.72825),  # 5
    (-0.5935, 0.0989, 1.72916),
    (0.0, 0.1697, None),
    (0.0, 0.0198, None),
    (0.731, 0.1978, 1.51633),
    (-0.6141, 0.0198, None),  # 10
    (2.6598, 0.1385, 1.51633),
    (-0.6012, 0.0893, None),
    (-0.3604, 0.1187, 1.84666),
    (-1.1869, 0.0791, None),
    (0.0, 0.5935, 1.51633),  # 15
    (0.0, 1.6815, 1.68893),
    (0.0, 0.2967, 1.51633),
    (0.0, -0.186758, None),  # 18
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
