"""Telephoto lens, 7 elements, 286.3 to 272.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10, d13
    1: (1e10, 73.26, 0.97, 100.596285),
    2: (5740.13, 71.24, 2.99, 100.594045),
}


def rows(d6, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (102.622, 26.63, 1.43387),  # 1
        (-175.716, 13.88, None),
        (-139.524, 5.92, 1.7859),
        (2217.866, 9.9, None),
        (166.212, 15.84, 1.48749),  # 5
        (-1016.657, d6, None),
        (41.348, 5.5, 1.7),
        (-151.406, 0.97, None),
        (-130.593, 1.0, 1.72151),
        (178.858, d10, None),  # 10
        (300.489, 4.5, 1.72151),
        (-51.557, 1.0, 1.6935),
        (31.571, d13, None),  # 13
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
print(json.dumps(out))
