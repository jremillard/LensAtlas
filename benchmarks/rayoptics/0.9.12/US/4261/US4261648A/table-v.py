"""Zoom lens, 12 elements, 0.589 to 1.624 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.029  # no value depends on it

POSITIONS = {  # d6, d11, d13, d24
    1: (0.056, 1.141, 0.644, 0.6964242),
    2: (0.66, 0.828, 0.353, 0.6965511),
    3: (1.018, 0.269, 0.554, 0.696909),
}


def rows(d6, d11, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (7.033, 0.114, 1.805),  # 1
        (2.143, 0.158, None),
        (2.796, 0.315, 1.603),
        (-15.015, 0.006, None),
        (1.869, 0.36, 1.651),  # 5
        (-77.656, d6, None),
        (0.0, 0.063, 1.713),
        (0.905, 0.177, None),
        (-2.511, 0.063, 1.643),
        (0.972, 0.164, 1.847),  # 10
        (3.401, d11, None),
        (2.347, 0.139, 1.62),
        (0.0, d13, None),
        (0.0, 0.158, None),
        (1.135, 0.151, 1.62),  # 15
        (-4.127, 0.006, None),
        (0.929, 0.148, 1.62),
        (1.421, 0.208, None),
        (-1.024, 0.237, 1.847),
        (0.948, 0.17, None),  # 20
        (17.254, 0.17, 1.713),
        (-0.726, 0.006, None),
        (0.831, 0.117, 1.67),
        (2.965, d24, None),  # 24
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
out["f_II"] = None  # this program cannot calculate it
print(json.dumps(out))
