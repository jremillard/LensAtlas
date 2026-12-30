"""Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21
    1: (18.505, 14.45755),
    2: (2.623, 20.83752),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (53.712, 1.5, 1.834),  # 1
        (17.985, 4.548, None),
        (21.167, 2.16, 1.84666),
        (48.131, 1.118, None),
        (-92.443, 2.3, 1.7725),  # 5
        (84.489, d6, None),
        (319.117, 1.5, 1.84666),
        (40.681, 2.747, 1.7725),
        (-65.765, 0.336, None),
        (33.373, 2.076, 1.834),  # 10
        (83.418, 0.2, None),
        (15.49, 6.269, 1.804),
        (81.853, 1.949, None),
        (3480.363, 1.4, 1.84666),
        (11.343, 2.43, None),  # 15
        (25.683, 1.4, 1.7552),
        (18.091, 2.587, None),
        (22.316, 4.808, 1.8061),
        (-30.523, 0.627, None),
        (-17.513, 2.0, 1.62004),  # 20
        (-29.23, d21, None),  # 21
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
