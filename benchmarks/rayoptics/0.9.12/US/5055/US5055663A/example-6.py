"""Laser scanning lens, 7 elements, 151.05 mm, f/5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 488.0  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-65.152, 13.0, 1.70425),  # 1
    (-111.735, 9.165, None),
    (-105.164, 26.743, 1.70425),
    (-96.591, 1.5, None),
    (-356.941, 20.496, 1.70425),  # 5
    (-175.795, 1.5, None),
    (3096.44, 19.698, 1.70425),
    (-416.198, 1.5, None),
    (330.069, 19.072, 1.70425),
    (1718.947, 1.5, None),  # 10
    (185.035, 35.0, 1.70425),
    (251.877, 1.5, None),
    (208.839, 40.0, 1.70425),
    (120.211, 116.110801, None),  # 14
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
