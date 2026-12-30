"""Zoom lens, 11 elements, 39.5 to 130 mm, f/3.9 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.067, 9.769, 8.5),
    2: (9.09, 3.746, 30.54),
    3: (11.836, 1.0, 56.995),
}


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-45.472, 1.5, 1.84666),  # 1
        (-105.785, 0.15, None),
        (85.583, 2.6, 1.497),
        (-133.005, 0.15, None),
        (41.913, 3.7, 1.497),  # 5
        (-64.302, d6, None),
        (-25.216, 1.0, 1.7725),
        (14.911, 3.0, 1.69895),
        (-74.331, 9.71, None),
        (40.637, 2.65, 1.48749),  # 10
        (-29.525, 0.15, None),
        (83.27, 4.25, 1.48749),
        (-11.927, 1.2, 1.84666),
        (-19.73, d14, None),
        (-47.721, 3.11, 1.80518),  # 15
        (-18.417, 0.15, None),
        (-25.781, 1.2, 1.64),
        (69.2, 4.95, None),
        (-12.485, 1.5, 1.7725),
        (-71.822, d20, None),  # 20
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
