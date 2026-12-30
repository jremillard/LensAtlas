"""Zoom lens, 8 elements, 40 to 60 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (14.5511, 5.360165),
    2: (0.7736, 35.00133),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (29.848, 3.0, 1.62588),  # 1
        (-156.733, 4.114, None),
        (-20.564, 1.623, 1.80518),
        (126.036, 1.5, None),
        (-25.326, 3.0, 1.60311),  # 5
        (-18.917, 2.465, None),
        (-108.301, 2.473, 1.60311),
        (-27.153, 0.085, None),
        (71.705, 2.448, 1.60311),
        (-55.851, d10, None),  # 10
        (-43.935, 2.618, 1.7552),
        (-27.477, 3.689, None),
        (-28.851, 1.445, 1.65844),
        (-214.464, 6.638, None),
        (-23.055, 1.615, 1.70154),  # 15
        (-37.823, d16, None),  # 16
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
