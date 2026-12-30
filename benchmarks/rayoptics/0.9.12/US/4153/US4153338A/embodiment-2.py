"""Zoom lens, 9 elements, 1 to 1.92547 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d17
    1: (1.38205, 1.1916),
    2: (0.64136, 1.42563),
    3: (0.0986, 1.7558),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (1.8793, 0.05, 1.6583),  # 1
        (0.6982, 0.3611, None),
        (-5.1364, 0.0556, 1.7725),
        (1.7429, 0.0053, None),
        (1.1355, 0.1828, 1.66998),  # 5
        (-8.5441, d6, None),
        (2.2816, 0.0833, 1.6515),
        (-6.4978, 0.0042, None),
        (1.0444, 0.0833, 1.618),
        (5.5636, 0.0042, None),  # 10
        (0.7455, 0.2083, 1.58913),
        (-1.5988, 0.0417, 1.5927),
        (0.7992, 0.1389, None),
        (-2.2505, 0.0417, 1.7495),
        (0.6741, 0.0722, None),  # 15
        (2.805, 0.0833, 1.60342),
        (-0.8461, d17, None),  # 17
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
