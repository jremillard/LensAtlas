"""Lithography lens, two times smaller, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (60.0, 1.9, 1.54697),  # 1
    (34.7, 8.5, 1.58258),
    (148.0, 0.1, None),
    (57.0, 4.1, 1.58258),
    (113.0, 0.1, None),  # 5
    (38.7, 10.0, 1.58258),
    (337.0, 5.7, 1.54697),
    (21.0, 24.1, None),
    (-24.2, 3.0, 1.57114),
    (-53.4, 13.0, 1.58258),  # 10
    (-18.0, 3.1, 1.54697),
    (-45.2, 0.1, None),
    (-270.0, 4.3, 1.58258),
    (-56.7, 0.1, None),
    (-470.0, 3.9, 1.58258),  # 15
    (-97.0, 95.5243, None),  # 16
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
