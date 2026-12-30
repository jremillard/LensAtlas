"""Projection lens, 6 elements, 1 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.05  # no value depends on it
DISTANCE = 8.113378  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.4133, 0.1413, 1.72),  # 1
    (-2.4883, 0.1479, None),
    (-0.4097, 0.0848, 1.80518),
    (0.5148, 0.1134, None),
    (-0.5332, 0.1512, 1.60311),  # 5
    (-0.4298, 0.1092, None),
    (1.1578, 0.1559, 1.697),
    (-2.0472, 0.1053, None),
    (0.9246, 0.0956, 1.7725),
    (-24.8952, 0.1017, 1.80518),  # 10
    (2.4866, 0.399703, None),  # 11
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
