"""Zoom lens, 7 elements, 7.5 to 21 mm, f/2.8 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.39  # no value depends on it

POSITIONS = {  # d6, d7, d15
    1: (36.617, 8.89, 9.222119),
    2: (15.448, 6.22, 11.89162),
    3: (3.0, 1.0, 17.11201),
}


def rows(d6, d7, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (23.515, 2.0, 1.6968),  # 1
        (12.7143, 5.0, None),
        (115.2348, 1.2, 1.6968),
        (16.9099, 1.2716, None),
        (14.5437, 3.0, 1.6727),  # 5
        (29.3162, d6, None),
        (0.0, d7, None),
        (9.4048, 9.1895, 1.6968),
        (-63.0975, 1.0, None),
        (-9.3636, 1.4285, 1.6727),  # 10
        (9.5615, 0.7, None),
        (25.143, 3.0, 1.6968),
        (-22.5982, 0.1624, None),
        (16.5896, 5.7135, 1.6968),
        (-107.093, d15, None),  # 15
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
