"""Camera lens, 9 elements, 392 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d15, d19
    1: (1e10, 27.0818, 18.3338, 95.96077),
    2: (3200.9989, 40.0572, 5.3584, 95.960168),
}


def rows(d10, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (204.548, 11.8, 1.49782),  # 1
        (-933.163, 1.0, None),
        (137.181, 16.6, 1.49782),
        (-741.847, 4.1, None),
        (-602.191, 5.2, 1.7495),  # 5
        (378.609, 52.18, None),
        (122.943, 3.5, 1.76684),
        (68.55, 2.0, None),
        (67.73, 10.4, 1.4645),
        (506.871, d10, None),  # 10
        (-536.039, 5.7, 1.6727),
        (-89.868, 2.5, 1.5168),
        (122.103, 3.85, None),
        (-216.174, 2.5, 1.54739),
        (88.049, d15, None),  # 15
        (228.492, 5.7, 1.5168),
        (-123.591, 56.5, None),
        (0.0, 2.0, 1.5168),
        (0.0, d19, None),  # 19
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
