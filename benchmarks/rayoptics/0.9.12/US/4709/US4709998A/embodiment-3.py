"""Telephoto lens, 9 elements, 100 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d17
    1: (1e10, 2.16, 33.634424),
    2: (1107.74231, 10.81, 33.640478),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (38.086, 3.92, 1.48749),  # 1
        (722.344, 0.17, None),
        (44.341, 3.98, 1.497),
        (-184.266, 0.91, None),
        (-169.021, 1.65, 1.6727),  # 5
        (74.825, 0.17, None),
        (26.266, 2.67, 1.48749),
        (56.149, 10.17, None),
        (200.934, 1.73, 1.80518),
        (-93.087, 0.97, 1.6125),  # 10
        (16.424, 18.28, None),
        (34.3, 1.59, 1.48749),
        (104.99, d13, None),
        (-180.05, 1.65, 1.63636),
        (-35.61, 0.91, None),  # 15
        (-33.61, 0.97, 1.6779),
        (-213.17, d17, None),  # 17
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
