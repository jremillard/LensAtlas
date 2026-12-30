"""Zoom lens, 17 elements, 36 to 102 mm, f/3.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d29
    1: (0.61, 16.389, 9.57, 47.438296),
    2: (10.38, 10.103, 6.086, 57.208834),
    3: (19.153, 5.687, 1.728, 65.986117),
}


def rows(d5, d12, d15, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (126.0, 1.2, 1.86074),  # 1
        (53.8, 8.5, 1.56883),
        (-715.0, 0.2, None),
        (43.5, 6.6, 1.6935),
        (227.997, d5, None),  # 5
        (198.0, 0.9, 1.84042),
        (19.3, 5.0, None),
        (684.623, 4.4, 1.7847),
        (-23.8, 0.9, 1.78797),
        (82.5, 0.9, None),  # 10
        (26.0, 1.8, 1.80518),
        (30.823, d12, None),
        (-21.78, 1.0, 1.6935),
        (32.384, 5.4, 1.79631),
        (-53.85, d15, None),  # 15
        (99.366, 3.8, 1.62041),
        (-74.78, 0.2, None),
        (77.588, 7.1, 1.56384),
        (-27.224, 1.0, 1.79504),
        (-67.643, 0.2, None),  # 20
        (32.846, 5.6, 1.48749),
        (-265.336, 7.1, None),
        (-151.036, 5.5, 1.80454),
        (29.181, 2.6, None),
        (690.119, 2.7, 1.62041),  # 25
        (-50.204, 0.2, None),
        (41.405, 7.1, 1.51118),
        (-22.753, 1.0, 1.78797),
        (-149.953, d29, None),  # 29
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
