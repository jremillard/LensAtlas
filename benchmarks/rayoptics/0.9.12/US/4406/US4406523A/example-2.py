"""Zoom lens, 11 elements, 24.7 to 48.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d21
    1: (22.11, 37.728527),
    2: (2.41, 60.384899),
}


def rows(d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (165.691, 1.7, 1.59551),  # 1
        (35.91, 3.25, None),
        (77.409, 4.62, 1.65016),
        (-191.023, 0.1, None),
        (54.535, 1.6, 1.697),  # 5
        (16.779, 5.86, None),
        (833.168, 1.4, 1.6779),
        (25.082, 2.31, None),
        (24.201, 3.18, 1.69895),
        (122.814, d10, None),  # 10
        (49.452, 2.87, 1.56873),
        (-76.259, 0.1, None),
        (33.414, 2.18, 1.51633),
        (38.051, 0.37, None),
        (20.451, 8.4, 1.64769),  # 15
        (-18.192, 3.53, 1.80518),
        (18.116, 2.54, None),
        (-204.73, 2.79, 1.5263),
        (-22.484, 0.1, None),
        (-63.841, 1.79, 1.54072),  # 20
        (-33.959, d21, None),  # 21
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
