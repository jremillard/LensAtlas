"""Endoscope objective, 5 elements, 0.825 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.041  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0916, 1.51633),  # 1
    (0.4946, 0.2108, None),
    (0.9964, 0.2199, 1.78472),
    (0.0, 0.1983, None),
    (0.0, 0.0916, 1.51633),  # 5
    (0.0, 0.0458, None),
    (-3.2009, 0.0687, 1.78472),
    (0.5537, 0.3551, 1.6968),
    (-0.9075, 0.2978, None),
    (1.2448, 0.9576, 1.72916),  # 10
    (0.0, 0.1833, 1.54814),
    (0.0, 0.3666, 1.514),
    (0.0, 0.1718, 1.497),
    (0.0, 0.0424, None),  # 14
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
