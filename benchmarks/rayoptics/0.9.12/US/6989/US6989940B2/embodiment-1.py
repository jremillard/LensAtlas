"""Zoom projection lens, 1.5 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d11, d14, d17
    1: (0.395, 0.005, 0.277, 0.234),
    2: (0.189, 0.03, 0.479, 0.214),
    3: (0.04, 0.043, 0.735, 0.093),
}


def rows(d7, d11, d14, d17):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (1.253, 0.18, 1.834),  # 1
        (-43.225, 0.041, 1.56384),
        (0.764, 0.403, None),
        (-1.335, 0.038, 1.62299),
        (0.995, 0.044, None),  # 5
        (1.088, 0.06, 1.834),
        (2.468, d7, None),
        (3.415, 0.064, 1.804),
        (-2.568, 0.064, None),
        (1.867, 0.1, 1.804),  # 10
        (-5.769, d11, None),
        (1.021, 0.207, 1.804),
        (-1.021, 0.032, 1.84666),
        (0.791, d14, None),
        (-1.002, 0.029, 1.48749),  # 15
        (1.002, 0.05, 1.8061),
        (2.345, d17, None),
        (-1.135, 0.035, 1.51742),
        (1.707, 0.039, None),
        (-5.159, 0.081, 1.618),  # 20
        (-0.882, 0.005, None),
        (1.411, 0.094, 1.7725),
        (-3.405, 0.167, None),
        (1.448, 0.081, 1.713),
        (0.0, 0.117, None),  # 25
        (0.0, 0.549, 1.51633),
        (0.0, 0.08384691, None),  # 27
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
