"""Zoom lens, 14 elements, 100 to 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (5.3739, 38.8614, 27.2117, 82.680424),
    2: (47.3739, 19.8138, 4.2593, 82.680454),
    3: (61.3739, 0.7662, 9.3069, 82.680531),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (141.1377, 3.0, 1.80518),  # 1
        (79.34557, 7.0, 1.58913),
        (1904.02193, 0.2, None),
        (109.96837, 5.0, 1.51633),
        (10912.13579, d5, None),  # 5
        (-636.35662, 1.5, 1.6968),
        (50.81062, 3.37554, None),
        (-58.74273, 1.5, 1.6968),
        (45.61285, 3.59112, 1.80518),
        (3405.77369, d10, None),  # 10
        (112.88949, 5.46909, 1.53172),
        (-34.8569, 2.4, 1.80518),
        (-64.13803, d13, None),
        (34.17055, 4.0, 1.51602),
        (91.21766, 1.0, None),  # 15
        (56.94571, 2.5, 1.80518),
        (28.62658, 3.95989, 1.5927),
        (71.95245, 33.39907, None),
        (148.09836, 3.5, 1.64),
        (-115.55797, 2.5229, None),  # 20
        (-30.00865, 1.5, 1.7725),
        (256.81878, 3.85319, 1.64769),
        (-65.3886, d23, None),  # 23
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
