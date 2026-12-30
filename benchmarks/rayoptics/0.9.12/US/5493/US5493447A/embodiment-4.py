"""Zoom lens, 11 elements, 39 to 107 mm, f/4.2 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d14, d20
    1: (2.8298, 4.3083, 13.3722, 7.181714),
    2: (12.3374, 2.5194, 5.6535, 25.747679),
    3: (18.1772, 1.1457, 1.1874, 46.89358),
}


def rows(d5, d8, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (84.663, 1.3, 1.80518),  # 1
        (39.6248, 3.0, 1.58913),
        (787.3008, 0.1, None),
        (20.0533, 2.0, 1.62041),
        (30.9558, d5, None),  # 5
        (-20.8912, 1.0, 1.79668),
        (23.6806, 2.5, 1.79504),
        (-55.9696, d8, None),
        (0.0, 1.0, None),
        (218.54, 2.0, 1.62041),  # 10
        (-32.7974, 0.1, None),
        (73.4875, 3.0, 1.5186),
        (-11.6767, 1.0, 1.78472),
        (-20.478, d14, None),
        (-33.0645, 2.5, 1.78472),  # 15
        (-17.6209, 1.0, None),
        (-19.1448, 1.3, 1.713),
        (-164.5709, 4.4, None),
        (-16.2067, 1.2, 1.713),
        (-51.9683, d20, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
