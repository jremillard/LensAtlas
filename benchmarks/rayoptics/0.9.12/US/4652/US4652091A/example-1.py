"""Zoom lens, 8 elements, 100 to 150 mm, f/5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d16
    1: (4.13, 3.78, 53.981981),
    2: (13.69, 37.63, 20.207333),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (42.98, 6.51, 1.713),  # 1
        (1359.36, 16.1, None),
        (-47.51, 0.98, 1.68893),
        (71.1, 0.28, None),
        (97.53, 2.22, 1.744),  # 5
        (-62.76, d6, None),
        (38.74, 1.16, 1.76182),
        (22.83, 4.97, None),
        (-84.8, 3.73, 1.84666),
        (-108.67, d10, None),  # 10
        (-32.96, 3.73, 1.54771),
        (481.3, 0.19, None),
        (553.87, 7.49, 1.834),
        (-61.86, 11.37, None),
        (184.33, 10.56, 1.713),  # 15
        (-74.38, d16, None),  # 16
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
