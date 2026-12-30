"""Eyepiece, 2 elements, 57.711 to 59.633 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (1.4, 2.2),
    2: (1.0, 1.4),
    3: (0.4, 0.2),
}


def rows(d2, d4):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (140.0, 79.65, 1.51633),  # 1
        (0.0, d2, None),
        (32.827, 1.5, 1.72825),
        (18.512, d4, None),
        (18.827, 5.0, 1.62041),  # 5
        (-2466.124, 0.0, None),  # 6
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
out["dioptre_1"] = None  # this program cannot calculate it
out["finder_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["finder_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
out["finder_3"] = None  # this program cannot calculate it
print(json.dumps(out))
