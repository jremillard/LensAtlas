"""Camera lens for an endoscope with a color-separating prism, 5 elements, 16.62 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.82  # no value depends on it

POSITIONS = {  # d10, d12
    1: (2.944, 3.145),
    2: (2.354, 3.735),
    3: (1.504, 4.585),
}


def rows(d10, d12):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.7, 1.7682),  # 1
        (0.0, 0.0, None),
        (0.0, 0.78, None),
        (12.383, 1.651, 1.91048),
        (-25.539, 1.0, None),  # 5
        (-12.209, 0.7, 1.60718),
        (8.899, 1.798, None),
        (-9.308, 2.6, 1.85505),
        (24.399, 2.6, 1.77621),
        (-9.542, d10, None),  # 10
        (22.092, 1.789, 1.77621),
        (-49.937, d12, None),
        (0.0, 1.09, 1.515),
        (0.0, 0.7, None),
        (0.0, 12.0, 1.60718),  # 15
        (0.0, 0.93, None),
        (0.0, 0.7, 1.51872),
        (0.0, 0.5, 1.51872),
        (0.0, 0.4, None),  # 19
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
