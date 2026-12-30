"""Projection lens, 10 elements, 70 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (71.628, 18.251, 1.834),  # 1
    (1252.6, 8.737, None),
    (-455.89, 2.4, 1.846663),
    (391.48, 0.1, None),
    (36.352, 2.858, 1.804199),  # 5
    (21.368, 13.785, None),
    (1597.3, 12.577, 1.589128),
    (35.524, 20.969, None),
    (443.61, 7.351, 1.696802),
    (-34.199, 0.1, None),  # 10
    (-44.538, 2.4, 1.672701),
    (-201.57, 0.1, None),
    (0.0, 26.994, None),
    (-100.09, 2.4, 1.846663),
    (123.95, 12.698, 1.589128),  # 15
    (-56.086, 0.1, None),
    (223.12, 8.179, 1.804199),
    (-138.739, 85.758, None),
    (88.897, 20.0, 1.804199),
    (205.17, 30.507041, None),  # 20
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
