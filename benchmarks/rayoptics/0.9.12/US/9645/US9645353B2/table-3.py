"""Camera lens, 13 elements, 85.959 mm, f/1.838. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (72.035, 5.488, 1.95375),  # 1
    (728.5398, 0.2, None),
    (49.2221, 7.366, 1.437),
    (-341.0822, 1.5, 1.834),
    (107.6632, 2.435, None),  # 5
    (444.3058, 1.5, 1.5168),
    (35.7914, 10.603, None),
    (38.3849, 5.977, 1.881),
    (13231.0876, 0.2, None),
    (647.1575, 1.3, 1.71736),  # 10
    (24.607, 6.742, 1.497),
    (315.6135, 1.491, None),
    (113.5779, 1.2, 1.64769),
    (27.7768, 5.158, None),
    (0.0, 4.5, None),  # 15
    (68.8655, 2.971, 1.881),
    (7309.6063, 0.5, None),
    (853.4621, 1.0, 1.6727),
    (63.6967, 4.448, None),
    (-39.5793, 1.0, 1.69895),  # 20
    (56.9319, 10.5, 1.95375),
    (-57.3431, 0.2, None),
    (678.7679, 5.0, 1.95375),
    (-126.0257, 39.3517, None),
    (0.0, 2.0, 1.5168),  # 25
    (0.0, 1.0, None),  # 26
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
