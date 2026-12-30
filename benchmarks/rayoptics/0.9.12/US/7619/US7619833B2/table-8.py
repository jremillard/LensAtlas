"""Projection lens, 14 elements, 15.94 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (36.219, 3.36, 1.5168),  # 1
    (96.846, 0.2, None),
    (24.269, 1.2, 1.834),
    (11.797, 5.26, None),
    (2398.608, 1.2, 1.7725),  # 5
    (16.248, 3.62, None),
    (-55.221, 2.87, 1.834),
    (13.987, 7.29, 1.7725),
    (-77.881, 0.33, None),
    (201.51, 6.1, 1.80518),  # 10
    (-28.798, 6.45, None),
    (-21.387, 3.62, 1.497),
    (-17.18, 18.88, None),
    (-55.714, 2.54, 1.62299),
    (-26.573, 1.88, None),  # 15
    (-16.667, 1.0, 1.7725),
    (21.993, 5.81, 1.56883),
    (-28.48, 1.46, None),
    (52.61, 6.6, 1.497),
    (-22.687, 0.2, None),  # 20
    (60.014, 1.2, 1.834),
    (19.687, 6.77, 1.48749),
    (-134.224, 34.0, None),
    (35.0, 20.0, 1.5168),
    (0.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6222944, None),  # 27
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
