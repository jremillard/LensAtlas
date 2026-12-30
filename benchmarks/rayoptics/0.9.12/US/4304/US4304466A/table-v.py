"""Zoom lens, 7 elements, 70 to 145 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15
    1: (65.56, 45.60413),
    2: (0.5, 80.46602),
}


def rows(d4, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-96.562, 2.29, 1.847),  # 1
        (-67.559, 3.72, None),
        (-64.829, 2.15, 1.697),
        (2317.622, d4, None),
        (70.843, 4.26, 1.518),  # 5
        (-258.148, 0.5, None),
        (48.02, 3.9, 1.517),
        (204.877, 3.35, None),
        (0.0, 0.5, None),
        (37.433, 9.23, 1.583),  # 10
        (200.054, 1.09, None),
        (639.684, 12.0, 1.847),
        (23.1, 21.78, None),
        (56.09, 2.23, 1.847),
        (138.502, d15, None),  # 15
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
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
