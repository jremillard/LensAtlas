"""Zoom lens, 15 elements, 100 to 400 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d17, d25
    1: (2.23, 50.85, 19.51, 74.827379),
    2: (47.88, 3.05, 21.66, 74.856035),
}


def rows(d9, d14, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (129.622, 6.8, 1.48749),  # 1
        (485.042, 0.8, None),
        (59.601, 9.1, 1.48749),
        (117.513, 2.3, None),
        (68.058, 3.8, 1.8061),  # 5
        (48.222, 20.07, None),
        (89.413, 10.2, 1.48749),
        (-135.866, 3.3, 1.68893),
        (-473.446, d9, None),
        (-367.978, 1.8, 1.7725),  # 10
        (49.672, 3.8, None),
        (-56.654, 2.0, 1.755),
        (34.364, 4.3, 1.84666),
        (317.867, d14, None),
        (105.947, 5.8, 1.48749),  # 15
        (-35.577, 2.2, 1.8061),
        (-58.808, d17, None),
        (44.742, 4.7, 1.48749),
        (-231.236, 2.2, 1.76182),
        (672.066, 46.08, None),  # 20
        (71.116, 3.3, 1.56732),
        (-452.605, 2.86, None),
        (-40.754, 1.9, 1.7725),
        (51.699, 4.9, 1.57309),
        (-74.09, d25, None),  # 25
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
