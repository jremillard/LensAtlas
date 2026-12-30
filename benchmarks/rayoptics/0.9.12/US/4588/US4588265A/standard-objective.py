"""Telecentric video lens 18.3 mm f/1.6, short end of a zoom. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.92  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (112.519, 2.5, 1.805),  # 1
    (63.5, 8.9, 1.622),
    (354.673, 0.1, None),
    (78.011, 6.83, 1.622),
    (413.791, 2.051, None),  # 5
    (74.511, 1.5, 1.696),
    (36.371, 6.89, None),
    (-78.902, 1.5, 1.696),
    (20.974, 4.24, 1.805),
    (39.997, 58.265, None),  # 10
    (55.725, 3.6, 1.622),
    (-114.147, 0.1, None),
    (28.944, 1.34, 1.805),
    (17.26, 6.0, 1.622),
    (1983.433, 11.114, None),  # 15
    (-98.122, 4.3, 1.805),
    (-11.858, 1.5, 1.696),
    (33.541, 2.57, None),
    (-10.993, 4.43, 1.805),
    (25.845, 6.14, 1.658),  # 20
    (-16.308, 0.18, None),
    (-184.976, 5.1, 1.568),
    (-28.828, 0.13, None),
    (32.121, 4.5, 1.568),
    (-127.822, 24.39377, None),  # 25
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
