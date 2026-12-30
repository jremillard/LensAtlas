"""Zoom lens, 10 elements, 102.69 to 193.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d17
    1: (3.249, 47.493, 24.121, 97.47415),
    2: (28.48, 22.262, 49.352, 97.258112),
    3: (49.182, 1.56, 70.054, 96.973421),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (132.817, 3.0, 1.64769),  # 1
        (65.29, 6.0, 1.6516),
        (557.645, d3, None),
        (-229.584, 2.0, 1.56873),
        (110.963, 4.0, None),  # 5
        (-73.683, 2.0, 1.755),
        (434.45, 5.0, 1.7552),
        (-112.23, d8, None),
        (176.246, 1.92, 1.78472),
        (65.907, 8.0, 1.6935),  # 10
        (-116.042, d11, None),
        (36.32, 5.05, 1.63854),
        (108.169, 5.72, None),
        (-243.74, 3.4, 1.56732),
        (36.744, 5.89, None),  # 15
        (1812.39, 5.45, 1.62299),
        (-90.179, d17, None),  # 17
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
