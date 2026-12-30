"""Zoom projection lens, 11 elements, 21.333 to 27.636 mm, f/2.4 to 2.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d22
    1: (15.961, 33.0),
    2: (9.094, 35.92),
    3: (3.813, 38.83),
}


def rows(d8, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (81.7, 4.46, 1.58913),  # 1
        (0.0, 0.1, None),
        (52.3, 2.55, 1.48749),
        (20.0, 8.38, None),
        (-172.4, 1.6, 1.83481),  # 5
        (26.4, 10.52, None),
        (40.3, 9.6, 1.84666),
        (85.81, d8, None),
        (70.2, 3.78, 1.72916),
        (-70.2, 0.1, None),  # 10
        (36.6, 2.61, 1.83481),
        (158.9, 3.0, None),
        (-43.0, 7.24, 1.8044),
        (15.1, 0.0, None),
        (15.1, 9.5, 1.497),  # 15
        (-106.0, 0.1, None),
        (26.2, 3.44, 1.83481),
        (-44.8, 0.11, None),
        (-139.4, 0.9, 1.68893),
        (18.0, 1.73, None),  # 20
        (67.7, 2.02, 1.804),
        (-67.7, d22, None),
        (0.0, 3.0, 1.48749),
        (0.0, 0.5, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
