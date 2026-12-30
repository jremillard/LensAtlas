"""Close-up lens, 7 elements, 36.05 mm, f/2.878. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (1e10, 1.6),
    2: (37.7, 21.6),
}


def rows(d10):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (48.89355, 1.117, 1.83483),  # 1
        (14.84912, 9.753, None),
        (27.61959, 3.6, 1.90366),
        (-56.02352, 4.909, None),
        (0.0, 3.099, None),  # 5
        (-26.79467, 2.0, 1.84666),
        (19.62647, 8.104, 1.48749),
        (-19.67172, 0.3, None),
        (119.69735, 2.8, 1.834),
        (-43.16307, d10, None),  # 10
        (37.98243, 2.0, 1.84666),
        (109.00939, 1.1, 1.62004),
        (20.07396, 39.772, None),  # 13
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
out["bf"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
