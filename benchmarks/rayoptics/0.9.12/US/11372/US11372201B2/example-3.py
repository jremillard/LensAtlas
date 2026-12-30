"""Telephoto lens, 11 elements, 582 mm, f/11.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d10
    1: (1e10, 73.9, 2.1),
    2: (4171.5, 55.33, 20.67),
}


def rows(d8, d10):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (133.448, 4.39, 1.59349),  # 1
        (245.324, 9.88, None),
        (54.814, 10.0, 1.43875),
        (-294.426, 8.61, None),
        (59.825, 5.12, 1.43875),  # 5
        (631.348, 1.04, None),
        (-254.244, 1.3, 1.741),
        (50.472, d8, None),
        (64.215, 1.81, 1.497),
        (103.624, d10, None),  # 10
        (0.0, 5.0, None),
        (-63.723, 1.0, 1.91082),
        (87.812, 3.0, 1.738),
        (-56.968, 11.15, None),
        (115.364, 3.17, 1.738),  # 15
        (-37.33, 2.45, 1.497),
        (180.804, 0.79, None),
        (-66.872, 1.38, 1.91082),
        (79.176, 2.11, None),
        (-814.769, 1.89, 1.48749),  # 20
        (-67.269, 178.41, None),  # 21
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
