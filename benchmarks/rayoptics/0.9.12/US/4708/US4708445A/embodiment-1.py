"""Camera lens, 9 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d16
    1: (1e10, 0.0006, 0.820908),
    2: (2.445496, 0.116, 1.323077),
}


def rows(d4, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (14.0333, 0.0294, 1.60342),  # 1
        (0.6959, 0.0196, None),
        (1.0209, 0.0784, 1.713),
        (-1.5891, d4, None),
        (0.5483, 0.1407, 1.7859),  # 5
        (1.0331, 0.0395, None),
        (-3.476, 0.0235, 1.60562),
        (0.5679, 0.2074, None),
        (-0.3035, 0.0216, 1.60729),
        (-0.5006, 0.0726, 1.7352),  # 10
        (-0.3651, 0.002, None),
        (-11.4878, 0.0468, 1.72),
        (-0.7911, 0.002, None),
        (2.7684, 0.0725, 1.72),
        (-0.7107, 0.0255, 1.80518),  # 15
        (-32.2084, d16, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
