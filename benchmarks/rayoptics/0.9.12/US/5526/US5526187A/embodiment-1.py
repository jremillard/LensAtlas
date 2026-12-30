"""Zoom lens, 11 elements, 29.003 to 84.937 mm, f/3.85 to 11.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (8.081, 8.524176),
    2: (2.5, 54.131736),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-25.483, 1.56, 1.80518),  # 1
        (-33.488, 0.47, None),
        (-82.617, 3.5, 1.63854),
        (-25.355, 1.93, None),
        (-16.42, 5.0, 1.8155),  # 5
        (9.975, 3.74, 1.71736),
        (-44.864, 0.12, None),
        (15.96, 2.5, 1.51823),
        (-10.749, 3.6, 1.834),
        (-14.81, 0.1, None),  # 10
        (53.692, 2.33, 1.48749),
        (-10.695, 4.88, 1.84666),
        (-24.797, d13, None),
        (-91.312, 2.25, 1.72825),
        (-14.627, 1.14, None),  # 15
        (-14.464, 1.1, 1.7725),
        (105.326, 3.75, None),
        (-9.121, 0.63, 1.757),
        (-26.268, d19, None),  # 19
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
print(json.dumps(out))
