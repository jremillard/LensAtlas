"""Zoom lens, 10 elements, 102.58 to 193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d17
    1: (5.936, 36.92, 14.577, 95.217742),
    2: (27.011, 15.846, 35.651, 94.982351),
    3: (42.146, 0.71, 50.786, 94.997657),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (83.643, 6.74, 1.6516),  # 1
        (-212.523, 2.49, 1.64769),
        (191.847, d3, None),
        (-315.514, 1.58, 1.51633),
        (73.972, 5.23, None),  # 5
        (-50.788, 1.58, 1.691),
        (129.457, 4.88, 1.68893),
        (-84.647, d8, None),
        (154.659, 1.51, 1.78472),
        (45.712, 7.36, 1.717),  # 10
        (-90.848, d11, None),
        (54.9, 5.19, 1.6935),
        (136.19, 8.55, None),
        (-180.558, 3.11, 1.60717),
        (62.987, 8.8, None),  # 15
        (206.328, 5.15, 1.697),
        (-227.955, d17, None),  # 17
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
