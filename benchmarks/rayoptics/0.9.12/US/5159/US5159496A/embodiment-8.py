"""Lithography lens, 1:1, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (110.0, 1.3, 1.54695),  # 1
    (37.0, 0.5, None),
    (37.5, 7.0, 1.5072),
    (-390.0, 0.1, None),
    (40.15, 5.3, 1.5072),  # 5
    (440.0, 0.1, None),
    (41.2, 7.5, 1.58258),
    (150.0, 5.0, None),
    (270.0, 7.0, 1.54695),
    (19.25, 20.8, None),  # 10
    (-19.25, 7.0, 1.54695),
    (-270.0, 5.0, None),
    (-150.0, 7.5, 1.58258),
    (-41.2, 0.1, None),
    (-440.0, 5.3, 1.5072),  # 15
    (-40.15, 0.1, None),
    (390.0, 7.0, 1.5072),
    (-37.5, 0.5, None),
    (-37.0, 1.3, 1.54695),
    (-110.0, 108.867, None),  # 20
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
