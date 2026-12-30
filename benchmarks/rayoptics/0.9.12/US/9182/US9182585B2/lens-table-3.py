"""Endoscope objective, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5353, 1.883),  # 1
    (1.1348, 0.5233, None),
    (0.0, 0.1337, None),
    (-5.5758, 1.2513, 2.0033),
    (-2.5855, 0.5342, None),  # 5
    (-34.9936, 0.3156, 1.48749),
    (0.0, 0.0669, None),
    (0.0, 0.9056, None),
    (-7.109, 0.6044, 1.883),
    (-2.2737, 0.0439, None),  # 10
    (3.6328, 0.9594, 1.6968),
    (-1.7382, 0.4014, 1.92286),
    (-7.3173, 0.1338, None),
    (0.0, 0.4148, 1.51633),
    (0.0, 0.5432, None),  # 15
    (0.0, 0.8029, 1.51633),
    (0.0, 0.0134, 1.513),
    (0.0, 0.8029, 1.506),  # 18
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
