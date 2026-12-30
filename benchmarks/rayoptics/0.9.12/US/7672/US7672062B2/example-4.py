"""Zoom projection lens, 15 elements, focal length 1 to 1.64, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d33
    1: (0.0827, 1.0584, 0.1553, 0.27, -0.0001331864),
    2: (0.7824, 0.4731, 0.1131, 0.1979, -0.0001441878),
    3: (1.1361, 0.1961, 0.0241, 0.2102, -0.000153582),
}


def rows(d6, d12, d16, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (6.4977, 0.1057, 1.80518),  # 1
        (2.8426, 0.2863, None),
        (8.4296, 0.1783, 1.5168),
        (0.0, 0.0071, None),
        (2.5961, 0.4015, 1.72916),  # 5
        (0.0, d6, None),
        (2.3221, 0.067, 1.497),
        (1.068, 0.3384, None),
        (-11.3254, 0.0599, 1.497),
        (0.9685, 0.0924, None),  # 10
        (1.0176, 0.1983, 1.72916),
        (1.9295, d12, None),
        (-1.8102, 0.0399, 1.58144),
        (1.4949, 0.4939, None),
        (3.9943, 0.1811, 1.80518),  # 15
        (-5.1325, d16, None),
        (4.0411, 0.1715, 1.713),
        (-12.5857, d18, None),
        (0.0, 1.2143, None),
        (-3.8982, 0.0681, 1.834),  # 20
        (2.685, 0.0503, None),
        (3.1841, 0.195, 1.497),
        (-1.9886, 0.0071, None),
        (2.6932, 0.3462, 1.497),
        (-1.3351, 0.0722, None),  # 25
        (-1.2841, 0.0564, 1.64769),
        (-4.1987, 0.0047, None),
        (5.35, 0.1515, 1.48749),
        (-5.35, 0.0047, None),
        (2.7493, 0.1477, 1.48749),  # 30
        (0.0, 0.4907, None),
        (0.0, 2.11, 1.51633),
        (0.0, d33, None),  # 33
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
