"""Camera lens, 9 elements, 294 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11
    1: (1e10, 28.67945, 11.92087),
    2: (2230.9761, 35.90653, 4.69379),
}


def rows(d6, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (101.7809, 4.0, 1.79631),  # 1
        (76.9969, 11.0, 1.49782),
        (648.8858, 65.6, None),
        (52.3582, 2.9, 1.79631),
        (36.4283, 12.7, 1.49782),  # 5
        (490.6807, d6, None),
        (-169.6578, 2.0, 1.796681),
        (159.2144, 2.0, None),
        (-369.6737, 6.0, 1.80384),
        (-34.8865, 2.0, 1.64),  # 10
        (48.7079, d11, None),
        (0.0, 1.5, None),
        (91.502, 5.5, 1.48749),
        (-66.3533, 3.0, 1.79504),
        (-95.3198, 109.391862, None),  # 15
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
