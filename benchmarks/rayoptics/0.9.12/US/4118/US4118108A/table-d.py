"""Projector zoom lens f/1.3, 1.83 times zoom, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d4, d13
    1: (0.136, 2.226, 0.4392),
    2: (2.007, 0.355, 0.4526),
}


def rows(d2, d4, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (3.249, 0.194, 1.504),  # 1
        (18.098, d2, None),
        (-9.679, 0.09, 1.652),
        (2.501, d4, None),
        (1.392, 0.219, 1.603),  # 5
        (-6.628, 0.006, None),
        (0.775, 0.313, 1.641),
        (3.993, 0.116, None),
        (-3.249, 0.316, 1.805),
        (-0.522, 0.064, 1.762),  # 10
        (0.411, 0.181, None),
        (0.685, 0.194, 1.788),
        (-2.267, d13, None),  # 13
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
