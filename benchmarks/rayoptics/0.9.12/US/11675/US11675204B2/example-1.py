"""Camera lens for an endoscope with a color-separating prism, 6 elements, 16.6 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.82  # no value depends on it

POSITIONS = {  # d12, d14
    1: (2.923, 3.18),
    2: (2.353, 3.75),
    3: (1.503, 4.6),
}


def rows(d12, d14):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.7, 1.7682),  # 1
        (0.0, 0.0, None),
        (0.0, 0.0, None),
        (11.73, 1.535, 1.91048),
        (-68.406, 2.109, None),  # 5
        (-17.344, 0.7, 1.73432),
        (8.46, 2.132, None),
        (-7.258, 2.261, 1.70444),
        (20.948, 2.8, 1.73234),
        (-11.199, 0.0, None),  # 10
        (-55.764, 1.672, 1.73234),
        (-17.236, d12, None),
        (21.247, 2.113, 1.6998),
        (-47.976, d14, None),
        (0.0, 1.09, 1.515),  # 15
        (0.0, 0.7, None),
        (0.0, 12.0, 1.60718),
        (0.0, 0.93, None),
        (0.0, 0.7, 1.51872),
        (0.0, 0.5, 1.51872),  # 20
        (0.0, 0.4, None),  # 21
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
