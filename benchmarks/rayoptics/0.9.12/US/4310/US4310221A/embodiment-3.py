"""Zoom lens, 6 elements, 94.276 to 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10
    1: (7.0, 68.46646),
    2: (12.5, 52.39019),
}


def rows(d5, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (37.359, 6.0, 1.58913),  # 1
        (93.471, 0.15, None),
        (54.505, 8.0, 1.7725),
        (-90.008, 2.0, 1.72825),
        (98.768, d5, None),  # 5
        (-90.867, 1.5, 1.6968),
        (30.044, 6.44, None),
        (132.58, 1.5, 1.64328),
        (26.314, 8.0, 1.713),
        (-60.71, d10, None),  # 10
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
