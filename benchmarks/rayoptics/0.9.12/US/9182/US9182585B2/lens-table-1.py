"""Endoscope objective, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6238, 1.883),  # 1
    (1.3366, 0.5758, None),
    (0.0, 0.093, None),
    (-15.4125, 0.452, 1.883),
    (3.0857, 0.2676, None),  # 5
    (4.6793, 1.0834, 1.69895),
    (-2.6759, 0.5759, None),
    (-21.7597, 0.3899, 1.883),
    (-28.0944, 0.2651, None),
    (0.0, 1.1697, None),  # 10
    (0.0, 0.739, 1.6968),
    (-3.1521, 0.0312, None),
    (0.0, 0.0468, None),
    (4.278, 1.2638, 1.6516),
    (-1.9266, 0.4679, 1.92286),  # 15
    (-5.2633, 0.078, None),
    (0.0, 0.0468, None),
    (0.0, 0.9357, 1.518),
    (0.0, 0.6263, None),
    (0.0, 0.7798, 1.51633),  # 20
    (0.0, 0.0156, 1.513),
    (0.0, 0.7798, 1.506),  # 22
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
