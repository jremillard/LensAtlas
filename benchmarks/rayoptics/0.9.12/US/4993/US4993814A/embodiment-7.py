"""Zoom lens, 7 elements, 9.2 to 22 mm, f/3 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (25.734, 0.01, 8.443427),
    2: (12.358, 3.999, 8.443355),
    3: (1.3, 11.884, 8.444326),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (25.534, 1.3, 1.713),  # 1
        (9.432, 3.1, None),
        (-53.092, 1.3, 1.713),
        (15.904, 1.0, None),
        (14.189, 3.1, 1.60565),  # 5
        (-86.284, d6, None),
        (9.987, 3.7, 1.6405),
        (-26.567, 1.3, None),
        (0.0, 1.8, None),
        (-8.128, 3.2, 1.7569),  # 10
        (9.899, 0.9, None),
        (17.197, 3.3, 1.7885),
        (-10.527, d13, None),
        (0.0, 15.168, 1.516),
        (0.0, d15, None),  # 15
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
