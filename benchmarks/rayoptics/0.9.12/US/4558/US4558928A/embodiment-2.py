"""Telephoto lens, 11 elements, 97.547 to 100 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d14, d19
    1: (10.19, 3.04, 17.92, 31.8741),
    2: (12.34, 3.28, 15.53, 31.87754),
    3: (16.74, 4.36, 10.05, 31.88738),
}


def rows(d8, d11, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (51.29, 10.99, 1.497),  # 1
        (-257.523, 0.19, None),
        (48.023, 7.05, 1.617),
        (184.055, 2.95, None),
        (-425.917, 2.82, 1.65412),  # 5
        (31.502, 2.85, None),
        (38.755, 6.43, 1.497),
        (396.639, d8, None),
        (-89.189, 3.67, 1.734),
        (-53.471, 2.04, 1.4645),  # 10
        (85.186, d11, None),
        (304.044, 4.12, 1.68893),
        (-51.869, 1.65, 1.52682),
        (29.373, d14, None),
        (69.887, 4.44, 1.788),  # 15
        (-43.89, 1.2, None),
        (-42.811, 1.39, 1.61293),
        (27.804, 4.2, 1.6779),
        (-355.714, d19, None),  # 19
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
