"""Endoscope objective, 4 elements, 1 mm, f/5.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5849, 1.883),  # 1
    (1.3488, 0.9358, None),
    (0.0, 0.5849, 1.51633),
    (0.0, 0.0585, None),
    (0.0, 3.3878, 1.883),  # 5
    (0.0, 0.0, None),
    (0.0, 0.1901, None),
    (4.7265, 1.1067, 1.72916),
    (-3.3389, 0.0731, None),
    (0.0, 0.8773, 1.521),  # 10
    (0.0, 0.1024, None),
    (2.5638, 1.9281, 1.58913),
    (-1.6295, 0.4533, 1.92286),
    (-17.7766, 0.5258, None),
    (0.0, 0.4825, 1.51633),  # 15
    (0.0, 0.0146, 1.513),
    (0.0, 0.5849, 1.61062),
    (0.0, -0.039703, None),  # 18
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
