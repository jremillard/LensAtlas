"""Telephoto lens, 12 elements, 195 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d21
    1: (1e10, 19.0, 14.9728, 58.783343),
    2: (1683.5, 29.097, 4.8758, 58.827743),
}


def rows(d9, d14, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (106.026, 18.0, 1.49782),  # 1
        (-4696.044, 0.3, None),
        (87.036, 22.0, 1.49782),
        (-431.253, 4.0, 1.6968),
        (201.047, 1.0, None),  # 5
        (73.272, 11.0, 1.49782),
        (172.53, 3.0, 1.78797),
        (39.02, 18.5, 1.49782),
        (426.343, d9, None),
        (-200.0, 3.0, 1.48749),  # 10
        (56.795, 5.2, None),
        (-280.501, 8.0, 1.80384),
        (-36.564, 3.0, 1.64),
        (49.573, d14, None),
        (0.0, 1.2, None),  # 15
        (105.103, 5.0, 1.7481),
        (-85.683, 2.5, None),
        (-40.904, 3.0, 1.80518),
        (-92.849, 7.0, None),
        (-316.419, 5.0, 1.64),  # 20
        (-48.897, d21, None),  # 21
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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
