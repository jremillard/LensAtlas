"""Television zoom lens with parallel light paths in the color prism, f = 13.9 to 39.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12
    1: (1.791, 15.056, 10.9252),
    2: (10.697, 9.92, 7.4),
    3: (15.599, 1.249, 10.9252),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (103.69299, 2.0, 1.80518),  # 1
        (36.80299, 7.44, 1.58913),
        (-90.86301, 0.12, None),
        (27.11501, 4.4, 1.58913),
        (96.972, d5, None),  # 5
        (-921.15894, 0.9, 1.62299),
        (11.497, 3.38, None),
        (-18.12801, 0.9, 1.51633),
        (15.291, 2.63, 1.80518),
        (76.146, d10, None),  # 10
        (34.963, 2.56, 1.58913),
        (-69.15401, d12, None),
        (0.0, 4.44, None),
        (-14.997, 0.0, 1.485),
        (-14.997, 1.2, 1.72916),  # 15
        (49.105, 2.0, 1.7552),
        (-63.243, 9.2, None),
        (-163.48, 3.5, 1.60311),
        (-23.866, 0.2, None),
        (88.85699, 1.2, 1.84666),  # 20
        (21.63, 5.7, 1.617),
        (-52.828, 0.2, None),
        (24.095, 3.0, 1.56873),
        (160.73, 2.0, None),
        (0.0, 32.0, 1.69471),  # 25
        (0.0, 1.0, None),
        (0.0, 6.6, 1.51633),
        (0.0, 5.67, None),  # 28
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
