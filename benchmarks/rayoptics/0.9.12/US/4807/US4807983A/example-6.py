"""Camera lens, 8 elements, 51.61 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d16
    1: (1e10, 4.0, 2.0, 2.0, 37.033132),
    2: (75.977381, 11.2, 24.0, 28.0, 38.131391),
}


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (65.2, 2.8, 1.7859),  # 1
        (-646.44, 0.15, None),
        (20.2, 2.97, 1.8061),
        (44.49, 0.7, None),
        (84.16, 2.07, 1.69895),  # 5
        (15.86, d6, None),
        (0.0, 5.0, None),
        (-13.84, 1.97, 1.72825),
        (-40.0, 2.86, 1.7859),
        (-17.84, 0.15, None),  # 10
        (-117.46, 2.3, 1.7725),
        (-31.52, d12, None),
        (-75.6, 2.5, 1.48749),
        (-44.81, d14, None),
        (-64.38, 1.6, 1.53172),  # 15
        (-117.76, d16, None),  # 16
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
