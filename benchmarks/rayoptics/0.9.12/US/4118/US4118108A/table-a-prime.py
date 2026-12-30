"""Projector zoom lens f/1.3, 1.83 times zoom, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d4, d12
    1: (0.133, 2.182, 0.3983),
    2: (1.967, 0.348, 0.4137),
}


def rows(d2, d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (3.366, 0.19, 1.501),  # 1
        (25.552, d2, None),
        (-10.498, 0.089, 1.651),
        (2.393, d4, None),
        (1.445, 0.215, 1.603),  # 5
        (-4.427, 0.006, None),
        (0.712, 0.307, 1.603),
        (3.565, 0.114, None),
        (-5.063, 0.393, 1.847),
        (0.396, 0.185, None),  # 10
        (0.689, 0.209, 1.784),
        (-1.505, d12, None),  # 12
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
