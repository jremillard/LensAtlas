"""Lithography lens, 1:1, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (123.6, 1.4, 1.54695),  # 1
    (42.94, 5.9, 1.5072),
    (-505.88, 0.1, None),
    (39.41, 4.77, 1.5072),
    (149.4, 0.1, None),  # 5
    (39.06, 10.0, 1.58258),
    (105.88, 10.0, 1.54695),
    (19.41, 23.52, None),
    (-19.41, 10.0, 1.54695),
    (-105.88, 10.0, 1.58258),  # 10
    (-39.06, 0.1, None),
    (-149.4, 4.77, 1.5072),
    (-39.41, 0.1, None),
    (505.88, 5.9, 1.5072),
    (-42.94, 1.4, 1.54695),  # 15
    (-123.6, 120.442, None),  # 16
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
