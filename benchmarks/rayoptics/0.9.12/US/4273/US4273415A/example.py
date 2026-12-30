"""Reproduction lens, 7 elements, 1 mm, f/3.5, magnification 1:12 to 1:2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.049  # no value depends on it

POSITIONS = {  # d3, d5, d12
    1: (0.021, 0.13, 0.7703248),
    2: (0.022, 0.129, 0.7871458),
    3: (0.023, 0.127, 0.8124665),
    4: (0.025, 0.124, 0.8544566),
    5: (0.027, 0.117, 0.9382705),
    6: (0.03, 0.106, 1.185881),
}


def rows(d3, d5, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.311, 0.11, 1.625),  # 1
        (7.784, 0.084, 1.584),
        (0.207, d3, None),
        (0.311, 0.03, 1.685),
        (0.498, d5, None),  # 5
        (-0.912, 0.023, 1.685),
        (-0.622, 0.03, None),
        (-0.181, 0.026, 1.629),
        (-1.243, 0.056, 1.67),
        (-0.23, 0.033, None),  # 10
        (-1.095, 0.033, 1.622),
        (-0.536, d12, None),  # 12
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
