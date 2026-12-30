"""Light field camera optics of a microscope, second example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (61.7717, 8.0, 1.48749),  # 1
    (-46.7738, 1.2, 1.801),
    (-139.3052, 3.6367, None),
    (66.2221, 4.463, 1.801),
    (-66.2221, 1.2, 1.6445),  # 5
    (38.0108, 8.7, None),
    (0.0, 23.0, 1.51633),
    (0.0, 40.0, None),
    (41.0478, 3.0, 1.68893),
    (23.9637, 4.98, None),  # 10
    (27.9811, 9.0, 1.497),
    (-48.3897, 3.44, None),
    (-59.7355, 3.0, 1.68893),
    (59.7355, 42.77, None),
    (178.9415, 4.5, 1.80518),  # 15
    (-100.5222, 84.42, None),
    (15.7517, 8.8, 1.68893),
    (12.2838, 4.54, None),
    (-23.8413, 7.9, 1.80518),
    (16.8959, 5.24, 1.497),  # 20
    (-27.3464, 0.22, None),
    (22.8104, 10.0, 1.497),
    (39.629, 18.18, None),
    (-110.4627, 10.0, 1.80518),
    (-38.4406, 20.0, None),  # 25
    (0.0, 6.25, 1.56384),
    (0.0, 11.0, None),
    (35.0232, 5.5, 1.497),
    (-64.8748, 4.5, None),
    (-50.5176, 2.0, 1.801),  # 30
    (0.0, 41.989, None),
    (62.6438, 3.0, 1.80518),
    (-77.4269, 8.3202, None),
    (-26.963, 2.0, 1.801),
    (40.795, 38.5908, None),  # 35
    (88.3639, 2.8, 1.80518),
    (57.3177, 4.3, None),
    (121.5478, 5.0, 1.497),
    (-35.0232, 22.9, None),  # 39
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
