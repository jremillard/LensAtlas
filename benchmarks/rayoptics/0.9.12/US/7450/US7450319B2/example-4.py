"""Zoom lens, 12 elements, 40.8 to 147.9 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d12, d23
    1: (4.95, 12.97, 13.7, 29.92),
    2: (41.7, 4.86, 10.54, 36.76),
    3: (56.43, 1.61, 1.5, 54.29),
}


def rows(d4, d11, d12, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (72.974, 3.42, 1.6031),  # 1
        (-221.186, 0.45, None),
        (-363.38, 1.8, 1.8052),
        (314.708, d4, None),
        (105.397, 1.41, 1.6712),  # 5
        (26.011, 3.92, None),
        (30.744, 0.98, 1.5315),
        (16.748, 2.82, 1.6869),
        (54.583, 1.48, None),
        (-38.745, 1.06, 1.7725),  # 10
        (136.36, d11, None),
        (0.0, d12, None),
        (84.87, 2.33, 1.4875),
        (-47.027, 0.15, None),
        (23.439, 4.17, 1.497),  # 15
        (-30.846, 1.14, 1.9167),
        (-204.81, 10.66, None),
        (167.137, 2.53, 1.8628),
        (-37.473, 0.28, None),
        (26.074, 2.4, 1.6988),  # 20
        (110.272, 1.73, None),
        (-35.799, 0.96, 1.9037),
        (23.352, d23, None),
        (0.0, 4.63, 1.5163),
        (0.0, 2.42, None),  # 25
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
