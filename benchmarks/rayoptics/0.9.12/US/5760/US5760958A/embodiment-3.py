"""Zoom lens, 7 elements, 38.999 to 87.38 mm, f/3.82 to 8.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (13.1796, 7.224857),
    2: (7.5746, 21.615694),
    3: (2.5116, 50.73726),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (17.147, 2.2, 1.51454),  # 1
        (46.703, 2.0, None),
        (-18.818, 2.3, 1.77279),
        (16.517, 7.0, 1.5186),
        (-16.409, 0.3, None),  # 5
        (30.082, 3.7, 1.49782),
        (-35.224, 1.2, None),
        (0.0, d8, None),
        (-101.873, 3.8, 1.7495),
        (-20.49, 1.3, None),  # 10
        (-22.677, 1.1, 1.86994),
        (4993.416, 6.0, None),
        (-13.767, 1.3, 1.59319),
        (-46.307, d14, None),  # 14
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
