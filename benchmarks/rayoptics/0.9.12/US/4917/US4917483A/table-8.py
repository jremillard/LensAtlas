"""Laser scanning lens, 5 elements, 100 to 70 mm, f/50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d5, d11
    1: (20.0, 3.53, 133.602022),
    2: (5.18, 37.77, 114.189109),
}


def rows(d1, d5, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (-40.603, 4.71, 1.6),
        (-55.421, 2.35, None),
        (-46.421, 2.35, 1.6),
        (-80.026, d5, None),  # 5
        (-79.012, 20.0, 1.65),
        (-58.09, 0.59, None),
        (-537.28, 22.0, 1.63),
        (-111.38, 0.29, None),
        (219.88, 13.53, 1.6),  # 10
        (-256.74, d11, None),  # 11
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
