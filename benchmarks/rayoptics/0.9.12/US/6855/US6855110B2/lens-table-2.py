"""Endoscope objective, 4 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3804, 1.883),  # 1
    (0.0, 0.1902, None),
    (0.0, 2.258, 1.883),
    (0.0, 0.1303, None),
    (0.0, 0.3804, 1.883),  # 5
    (0.8526, 0.2092, None),
    (0.0, 0.3215, None),
    (1.712, 0.499, 1.84666),
    (0.856, 1.1413, 1.51633),
    (-1.1315, 0.716, None),  # 10
    (0.0, 0.0951, None),
    (2.0201, 0.763, 1.788),
    (0.0, 0.0285, None),
    (0.0, 1.1413, 1.514),
    (0.0, 0.0285, None),  # 15
    (0.0, 0.3804, 1.883),
    (0.0, 0.1902, None),
    (0.0, 0.7609, 1.883),
    (0.0, 0.2853, 1.497),
    (0.0, 0.0285, None),  # 20
    (0.0, 6.6869e-05, None),  # 21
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
