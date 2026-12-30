"""Endoscope objective, 9 elements, 1.075 to 1.318 mm, f/3.454 to 3.752. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 10
EPD = 0.054  # no value depends on it

POSITIONS = {  # d7, d9, d10, d12
    1: (0.772, 0.1884, 0.4165, 0.6307),
    2: (0.0706, 0.8898, 0.7444, 0.3028),
}


def rows(d7, d9, d10, d12):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.383, 1.88815),  # 1
        (1.3137, 1.054, None),
        (153.3896, 0.797, 1.51825),
        (-3.5841, 0.38, None),
        (-2.2715, 0.542, 1.72733),  # 5
        (7.377, 0.752, 1.77621),
        (-2.6647, d7, None),
        (2.832, 0.718, 1.59667),
        (-19.9623, d9, None),
        (0.0, d10, None),  # 10
        (-6.107, 0.903, 1.70442),
        (4.5555, d12, None),
        (3.8753, 0.766, 1.77621),
        (-46.7115, 0.032, None),
        (2.6535, 1.325, 1.69979),  # 15
        (-2.8117, 0.478, 1.97189),
        (-38.5243, 0.162, None),
        (0.0, 0.32, 1.51825),
        (0.0, 0.5, None),
        (0.0, 0.48, 1.51825),  # 20
        (0.0, 0.4, 1.51825),
        (0.0, 0.0, None),  # 22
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
