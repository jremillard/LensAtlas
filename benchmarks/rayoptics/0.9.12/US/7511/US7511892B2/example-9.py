"""Magnifying endoscope objective, 10 elements, up to 3.05 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.069  # no value depends on it

POSITIONS = {  # object distance, d7, d10, d13
    1: (17.522, 2.245, 2.936, 0.689),
    2: (0.65, 1.781, 2.73, 1.359),
    3: (0.02, 0.419, 0.418, 5.033),
}


def rows(d7, d10, d13):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.48, 1.88814),  # 1
        (1.2121, 1.042, None),
        (0.0, 0.43, 1.52498),
        (0.0, 0.282, None),
        (2.6508, 0.995, 1.73234),  # 5
        (-2.1247, 0.226, 1.70442),
        (1.8097, d7, None),
        (6.0358, 0.746, 1.77621),
        (-2.6191, 0.226, 1.85504),
        (-3.8066, d10, None),  # 10
        (3.141, 0.791, 1.88815),
        (18.8883, 0.068, None),
        (0.0, d13, None),
        (-6.2159, 0.204, 1.9343),
        (1.3555, 0.696, 1.48915),  # 15
        (1.7117, 0.313, None),
        (2.4076, 0.562, 1.88815),
        (461.5298, 0.145, None),
        (-7.4063, 0.678, 1.85504),
        (-3.1809, 0.271, None),  # 20
        (0.0, 0.6, 1.51564),
        (0.0, 0.2, None),
        (0.0, 0.4, 1.51825),
        (0.0, 0.0, None),  # 24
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
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
