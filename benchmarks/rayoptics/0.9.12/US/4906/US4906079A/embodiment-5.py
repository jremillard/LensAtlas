"""Zoom lens, 9 elements, 9.291 to 26.234 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 0.501, 16.712, 0.2455874),
    2: (9.247, 1.21, 7.356, 0.2457057),
    3: (16.481, 0.5, 0.832, 0.2455539),
}


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (23.8234, 1.2, 1.84666),  # 1
        (18.6794, 0.57, None),
        (20.0086, 6.3, 1.6968),
        (177.862, d4, None),
        (33.4039, 0.9, 1.6968),  # 5
        (8.6186, 3.5, None),
        (-18.3635, 1.0, 1.6968),
        (38.2427, d8, None),
        (22.4777, 2.0, 1.84666),
        (-128.121, d10, None),  # 10
        (0.0, 1.5, None),
        (21.4125, 7.0026, 1.834),
        (-19.9397, 0.4, None),
        (-11.5463, 1.0, 1.84666),
        (24.2984, 1.9619, None),  # 15
        (197.3237, 4.0, 1.6968),
        (-13.1165, 0.15, None),
        (34.9126, 2.9, 1.6968),
        (-34.9024, 1.0, None),
        (0.0, 12.0, 1.51633),  # 20
        (0.0, 0.3, None),
        (0.0, 6.0, 1.54771),
        (0.0, 2.5, None),
        (0.0, 1.0, 1.51633),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
