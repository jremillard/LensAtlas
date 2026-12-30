"""Zoom lens, 17 elements, 82 to 196 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d20, d30
    1: (3.5748, 27.4422, 17.5694, 54.03066),
    2: (40.2333, 4.7004, 3.6527, 54.0305),
}


def rows(d8, d15, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (93.943, 3.0, 1.75692),  # 1
        (66.968, 12.0, 1.49782),
        (-591.842, 11.5164, None),
        (82.317, 3.5, 1.80458),
        (70.353, 8.0, 1.5168),  # 5
        (488.183, 1.5452, None),
        (380.326, 3.5, 1.6968),
        (157.177, d8, None),
        (-265.131, 2.0, 1.64),
        (57.108, 5.2, None),  # 10
        (-98.191, 2.0, 1.64),
        (38.71, 5.6, 1.7847),
        (1975.11, 2.5, None),
        (-82.183, 2.5, 1.64),
        (162.906, d15, None),  # 15
        (348.643, 3.8, 1.51835),
        (-94.431, 0.2, None),
        (149.791, 7.8, 1.51835),
        (-44.134, 2.3, 1.7552),
        (-114.778, d20, None),  # 20
        (33.083, 7.0, 1.49782),
        (93.501, 0.2, None),
        (44.457, 5.0, 1.53996),
        (79.986, 1.5, None),
        (71.472, 3.0, 1.80458),  # 25
        (36.691, 17.6, None),
        (66.042, 5.5, 1.62588),
        (-77.523, 4.45, None),
        (-30.215, 3.0, 1.79668),
        (-85.754, d30, None),  # 30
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
