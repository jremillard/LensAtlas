"""Endoscope objective, 5 elements, 0.817 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.041  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0886, 1.51633),  # 1
    (0.4836, 0.2039, None),
    (0.8595, 0.2127, 1.78472),
    (0.0, 0.1817, None),
    (0.0, 0.0886, 1.51633),  # 5
    (0.0, 0.0443, None),
    (-2.185, 0.0665, 1.78472),
    (0.5047, 0.3434, 1.6968),
    (-0.8824, 0.2437, None),
    (1.163, 0.926, 1.72916),  # 10
    (0.0, 0.1772, 1.54814),
    (0.0, 0.3545, 1.514),
    (0.0, 0.1661, 1.497),
    (0.0, 0.041, None),  # 14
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
