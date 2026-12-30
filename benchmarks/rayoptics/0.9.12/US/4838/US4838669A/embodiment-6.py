"""Zoom lens, 8 elements, 36 to 67.9 mm, f/4.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (10.827, 6.996227),
    2: (5.474, 20.359817),
    3: (1.845, 37.447132),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (18.418, 2.62, 1.744),  # 1
        (47.413, 1.6, None),
        (-20.759, 1.57, 1.8044),
        (19.264, 0.84, None),
        (27.319, 6.29, 1.56873),  # 5
        (-20.402, 0.15, None),
        (43.589, 2.75, 1.56873),
        (-23.748, 0.5, None),
        (-50.103, 1.63, 1.713),
        (-63.01, 1.5, None),  # 10
        (0.0, d11, None),
        (325.39, 3.88, 1.53172),
        (-16.879, 0.19, None),
        (-26.717, 1.2, 1.741),
        (87.199, 4.68, None),  # 15
        (-11.175, 1.75, 1.72916),
        (-26.861, d17, None),  # 17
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
