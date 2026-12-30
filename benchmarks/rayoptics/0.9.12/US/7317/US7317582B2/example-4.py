"""Zoom projection lens, 17 elements, 27.84 to 37.84 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19, d27, d35, d37
    1: (46.8, 10.6, 3.17, 14.41, 4.893741),
    2: (5.9, 9.18, 4.61, 21.98, 4.910273),
}


def rows(d12, d19, d27, d35, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (95.0, 3.3, 1.78472),  # 1
        (59.51, 8.4, None),
        (102.25, 13.2, 1.58913),
        (-487.0, 0.8, None),
        (66.87, 2.5, 1.497),  # 5
        (33.58, 15.0, None),
        (-221.56, 2.0, 1.497),
        (45.2, 7.0, None),
        (260.0, 2.0, 1.497),
        (65.24, 0.9, None),  # 10
        (46.3, 7.0, 1.71736),
        (123.0, d12, None),
        (67.7, 2.6, 1.883),
        (35.65, 22.8, None),
        (0.0, 1.0, None),  # 15
        (131.5, 4.3, 1.71736),
        (-90.8, 15.2, None),
        (-54.2, 9.8, 1.56883),
        (-41.54, d19, None),
        (-48.75, 2.6, 1.835),  # 20
        (133.5, 0.5, None),
        (169.0, 8.6, 1.497),
        (-62.14, 0.5, None),
        (-6982.0, 5.7, 1.497),
        (-81.8, 0.3, None),  # 25
        (70.6, 10.9, 1.4565),
        (-120.0, d27, None),
        (380.0, 2.7, 1.834),
        (60.1, 4.5, None),
        (257.0, 7.5, 1.497),  # 30
        (-102.0, 4.7, None),
        (-46.3, 2.5, 1.834),
        (-50.9, 0.7, None),
        (168.29, 10.0, 1.4565),
        (-93.8, d35, None),  # 35
        (0.0, 88.0, 1.5168),
        (0.0, d37, None),  # 37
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
