"""Zoom lens, 11 elements, 38.8 to 110.5 mm, f/4.2 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d15, d21
    1: (1.9829, 3.1351, 3.7777, 14.9653, 10.709499),
    2: (15.169, 5.6468, 1.2661, 1.7992, 52.231386),
}


def rows(d3, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (44.2231, 3.893, 1.5186),  # 1
        (-35.3554, 1.381, 1.86074),
        (-60.722, d3, None),
        (-33.6215, 1.256, 1.77279),
        (17.8851, 1.005, None),  # 5
        (17.42, 2.135, 1.7552),
        (-99.3335, d7, None),
        (-25.5918, 1.256, 1.77279),
        (1482.1175, d9, None),
        (0.0, 1.884, None),  # 10
        (61.3242, 2.009, 1.62041),
        (-28.1749, 0.126, None),
        (42.1637, 3.391, 1.5186),
        (-12.3414, 1.507, 1.80518),
        (-24.9531, d15, None),  # 15
        (-53.1732, 2.888, 1.80518),
        (-22.2089, 0.628, None),
        (-50.8223, 1.507, 1.84042),
        (-117.1486, 4.144, None),
        (-14.3806, 1.507, 1.77279),  # 20
        (-295.719, d21, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
