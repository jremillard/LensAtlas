"""Optical disc lens or collimator, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 441.6  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 39.04  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (1.1559, 0.1648, 1.69827),  # 1
    (0.889, 0.163, None),
    (1.2571, 0.4084, 1.52564),
    (-3.391, 0.1648, None),
    (-1.2088, 0.1575, 1.69827),  # 5
    (0.0, 0.0238, None),
    (12.511, 0.4524, 1.49549),
    (-1.1727, 0.4286, None),
    (0.9474, 0.3425, 1.49549),
    (3.0668, 0.1465, None),  # 10
    (0.4277, 0.2821, 1.46654),
    (1.1172, 0.274, None),  # 12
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
