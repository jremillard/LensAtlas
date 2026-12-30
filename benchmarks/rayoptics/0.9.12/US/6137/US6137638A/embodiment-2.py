"""Zoom projection lens, 12 elements, 34.082 to 42.602 mm, f/2.02 to 2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d14
    1: (10.994, 9.553, 9.246, 8.357),
    2: (7.139, 11.756, 13.503, 5.752),
    3: (3.93, 12.137, 18.241, 3.843),
}


def rows(d5, d8, d11, d14):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (69.977, 2.3, 1.717),  # 1
        (27.143, 7.2, None),
        (-356.519, 2.5, 1.68893),
        (26.022, 6.5, 1.84666),
        (53.913, d5, None),  # 5
        (69.191, 11.5, 1.8061),
        (-25.615, 2.1, 1.84666),
        (-114.678, d8, None),
        (51.028, 5.7, 1.6968),
        (-101.641, 5.1, None),  # 10
        (0.0, d11, None),
        (-36.011, 2.1, 1.51742),
        (26.34, 3.4, 1.84666),
        (38.609, d14, None),
        (-151.707, 2.3, 1.84666),  # 15
        (35.123, 11.1, 1.58913),
        (-43.939, 0.2, None),
        (108.685, 5.7, 1.62041),
        (-110.134, 0.2, None),
        (48.158, 6.4, 1.6228),  # 20
        (347.812, 5.0, None),
        (0.0, 30.0, 1.5168),
        (0.0, 6.534, None),  # 23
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
