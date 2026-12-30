"""Projection television lens with gap for a mirror, 23.83 mm F/4.5, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (142.84549, 8.9, 1.6998),  # 1
    (2664.39249, 0.1, None),
    (142.87467, 3.0, 1.61686),
    (30.66992, 7.58, None),
    (92.27039, 3.0, 1.64129),  # 5
    (29.69118, 47.65, None),
    (555.51124, 21.91, 1.81264),
    (-67.07983, 44.63, None),
    (-100.21012, 2.57, 1.81264),
    (42.13455, 13.71, 1.73234),  # 10
    (-63.35782, 0.1, None),
    (410.78378, 4.96, 1.6998),
    (-132.22409, 0.1, None),
    (118.11951, 7.84, 1.6998),
    (0.0, 5.0, None),  # 15
    (0.0, 51.0, 1.51872),
    (0.0, 10.9728, None),  # 17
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
