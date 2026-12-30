"""Camera lens, 11 elements, 1 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.0262, 0.3833, 1.48749),  # 1
    (4.9948, 0.0048, None),
    (1.0052, 0.0605, 1.788),
    (0.6688, 0.3712, None),
    (2.7154, 0.0484, 1.788),  # 5
    (0.7346, 0.2421, None),
    (36.3424, 0.121, 1.72916),
    (-4.6046, 0.0048, None),
    (1.0454, 0.0484, 1.6425),
    (0.5394, 0.2017, None),  # 10
    (0.0, 0.0484, 1.51633),
    (0.0, 0.0202, None),
    (1.1554, 0.0403, 1.72),
    (0.5717, 0.4236, 1.64769),
    (-1.0499, 0.0807, None),  # 15
    (-2.2593, 0.4236, 1.72342),
    (-0.5011, 0.0484, 1.80518),
    (2.4512, 0.0403, None),
    (-3.2693, 0.1412, 1.56965),
    (-0.7181, 0.0048, None),  # 20
    (-9.516, 0.1009, 1.60311),
    (-1.3603, 1.952317, None),  # 22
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
