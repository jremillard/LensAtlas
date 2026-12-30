"""Endoscope objective, 8 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.609, 1.883),  # 1
    (1.7677, 1.1244, None),
    (0.0, 0.0459, None),
    (0.0, 1.1218, None),
    (-6.7859, 0.4546, 1.883),  # 5
    (3.4679, 0.3788, None),
    (-34.9131, 0.7425, 1.92286),
    (-3.0411, 0.6829, None),
    (-108.8804, 0.7184, 1.51633),
    (0.0, 0.9804, None),  # 10
    (0.0, 0.1515, None),
    (-10.7619, 0.894, 1.53172),
    (-1.697, 0.3788, 2.0033),
    (-2.2508, 0.0758, None),
    (5.4666, 0.9092, 1.48749),  # 15
    (-2.1303, 0.4546, 1.92286),
    (-3.6797, 0.2995, None),
    (0.0, 0.9983, 1.51633),
    (0.0, 1.2678, None),
    (0.0, 0.0399, None),  # 20
    (0.0, 2.3161, 1.51633),
    (0.0, 1.4975, 1.61062),  # 22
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
