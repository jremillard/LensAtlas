"""Zoom lens, 12 elements, 34.5 to 70 mm, f/4.3 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d23
    1: (4.39, 12.65, 38.5),
    2: (16.64, 7.14, 44.09),
    3: (23.59, 2.09, 52.05),
}


def rows(d5, d12, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (217.901, 1.5, 1.84666),  # 1
        (89.378, 5.89, 1.65844),
        (-464.394, 0.1, None),
        (38.347, 5.0, 1.6968),
        (54.807, d5, None),  # 5
        (69.474, 1.1, 1.8044),
        (15.035, 7.85, None),
        (1001.82, 5.26, 1.74077),
        (-14.511, 1.2, 1.783),
        (44.447, 0.1, None),  # 10
        (24.082, 2.6, 1.84666),
        (46.226, d12, None),
        (0.0, 1.2, None),
        (17.708, 5.0, 1.48749),
        (-17.064, 0.36, None),  # 15
        (-15.159, 1.1, 1.62004),
        (-130.787, 6.12, None),
        (-188.532, 2.67, 1.618),
        (-20.102, 0.15, None),
        (107.024, 4.14, 1.7725),  # 20
        (-44.701, 3.45, None),
        (-14.926, 1.0, 1.70035),
        (-723.881, d23, None),  # 23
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
