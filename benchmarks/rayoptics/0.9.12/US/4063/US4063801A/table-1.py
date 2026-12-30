"""Telephoto lens, 7 elements, 251.4 to 278.6 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d12
    1: (1e10, 52.56, 1.22, 104.9728),
    2: (4730.27, 54.06, 6.09, 98.6093),
}


def rows(d6, d9, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (173.019, 14.05, 1.618),  # 1
        (-202.393, 23.17, None),
        (-114.403, 5.2, 1.73),
        (3480.006, 51.78, None),
        (183.248, 7.78, 1.618),  # 5
        (-231.576, d6, None),
        (65.632, 4.0, 1.7),
        (595.39, 1.0, 1.65),
        (84.857, d9, None),
        (100.459, 3.0, 1.735),  # 10
        (-176.924, 1.0, 1.6935),
        (39.579, d12, None),  # 12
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_near"] = focus(lens)
print(json.dumps(out))
