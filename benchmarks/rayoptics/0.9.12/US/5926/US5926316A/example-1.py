"""Zoom projection lens for liquid crystal panels, f = 104.02 to 166.44 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (54.65, 95.0),
    2: (0.19, 137.73),
}


def rows(d4, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (1929.596, 3.85, 1.66966),  # 1
        (64.554, 19.97, None),
        (78.744, 4.2, 1.81185),
        (115.892, d4, None),
        (0.0, 0.5, None),  # 5
        (138.97, 6.5, 1.69948),
        (-163.844, 0.2, None),
        (52.603, 6.1, 1.69948),
        (193.05, 0.2, None),
        (64.648, 11.32, 1.65175),  # 10
        (40.488, 4.81, None),
        (-89.532, 10.0, 1.73365),
        (60.51, 5.47, None),
        (-56.603, 6.36, 1.60524),
        (-43.074, 0.16, None),  # 15
        (222.053, 5.6, 1.51805),
        (-134.791, d17, None),
        (186.863, 19.0, 1.51805),
        (-167.457, 12.4323, None),  # 19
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
