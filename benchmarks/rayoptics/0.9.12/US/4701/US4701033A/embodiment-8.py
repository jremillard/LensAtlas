"""Zoom lens, 10 elements, 39 to 62 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d14, d18
    1: (2.0, 6.743, 12.557, 10.914171),
    2: (17.284, 2.243, 3.028, 24.944486),
}


def rows(d5, d8, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (72.389, 1.5, 1.84666),  # 1
        (36.269, 3.3, 1.7545),
        (92.027, 0.15, None),
        (21.276, 3.2, 1.6968),
        (36.442, d5, None),  # 5
        (-71.032, 1.1, 1.6968),
        (26.695, 1.7, 1.84666),
        (81.505, d8, None),
        (26.757, 2.2, 1.7725),
        (-28.036, 0.55, None),  # 10
        (-15.975, 0.8, 1.75),
        (30.496, 2.373, None),
        (106.499, 3.28, 1.8075),
        (-18.217, d14, None),
        (-28.199, 2.0, 1.7725),  # 15
        (-25.09, 0.8, None),
        (-23.072, 1.2, 1.7725),
        (-603.5, d18, None),  # 18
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
print(json.dumps(out))
