"""Telephoto lens, 10 elements, 351.85 to 390 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15, d18
    1: (5.023, 16.119, 157.1549),
    2: (16.154, 4.988, 157.1541),
}


def rows(d10, d15, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (184.455, 15.001, 1.4952),  # 1
        (-393.218, 0.54, None),
        (163.41, 15.0, 1.4952),
        (-1234.902, 3.0, None),
        (-489.893, 4.0, 1.721),  # 5
        (345.051, 89.721, None),
        (-104.848, 2.0, 1.6935),
        (-179.807, 2.051, None),
        (968.373, 5.0, 1.5168),
        (-138.949, d10, None),  # 10
        (-1249.828, 6.5, 1.70055),
        (-71.112, 1.5, 1.62041),
        (268.642, 4.0, None),
        (-309.437, 2.0, 1.5725),
        (90.779, d15, None),  # 15
        (2039.775, 2.0, 1.6727),
        (98.535, 6.5, 1.60311),
        (-115.864, d18, None),  # 18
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
print(json.dumps(out))
