"""Zoom copying lens, 6 elements, 198.27 mm at 1 : 1, f/7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d10, d12
    1: (374.785, 3.0, 3.33, 378.3348),
    2: (458.525, 6.21, 6.89, 287.8193),
}


def rows(d2, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-80.002, 2.6, 1.58144),  # 1
        (-198.716, d2, None),
        (83.317, 6.65, 1.6968),
        (-94.633, 7.57, None),
        (-53.975, 2.0, 1.58267),  # 5
        (-329.112, 3.41, None),
        (-424.533, 2.0, 1.58267),
        (59.209, 7.57, None),
        (103.883, 6.65, 1.6968),
        (-71.846, d10, None),  # 10
        (198.716, 2.6, 1.58144),
        (80.002, d12, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
