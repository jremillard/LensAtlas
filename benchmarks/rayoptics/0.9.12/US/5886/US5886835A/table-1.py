"""Relay lens at natural size, NA 0.32, for deep red light. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 1.01  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 12.7, 1.512797),  # 1
    (0.0, 3.3, None),
    (-500.24596, 4.0, 1.79093),
    (77.32817, 18.5, None),
    (-294.33699, 12.0, 1.728609),  # 5
    (-87.59558, 31.2, None),
    (-354.84245, 21.0, 1.706538),
    (-78.9094, 0.3, None),
    (82.10719, 20.0, 1.706538),
    (-734.20847, 0.3, None),  # 10
    (57.23681, 18.0, 1.584404),
    (-186.621, 4.0, 1.79093),
    (37.52125, 13.7, None),
    (0.0, 13.7, None),
    (-37.52125, 4.0, 1.79093),  # 15
    (186.621, 18.0, 1.584404),
    (-57.23681, 0.3, None),
    (734.20847, 20.0, 1.706538),
    (-82.10719, 0.3, None),
    (78.9094, 21.0, 1.706538),  # 20
    (354.84245, 31.2, None),
    (87.59558, 12.0, 1.728609),
    (294.33699, 18.5, None),
    (-77.32817, 4.0, 1.79093),
    (500.24596, 3.3, None),  # 25
    (0.0, 12.7, 1.512797),
    (0.0, 1.01, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["total_length"] = None  # this program cannot calculate it
print(json.dumps(out))
