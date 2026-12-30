"""Camera lens, 7 elements, 146.97 mm, f/2.9, at three distances. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d15
    1: (1e10, 30.18, 76.37),
    2: (5866.54, 24.56, 81.99),
    3: (1037.91, 1.22, 105.33),
}


def rows(d7, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (55.096, 9.81, 1.72916),  # 1
        (344.587, 0.31, None),
        (47.0, 5.51, 1.618),
        (73.35, 4.9, None),
        (228.536, 3.0, 1.64769),  # 5
        (32.889, 9.94, None),
        (0.0, d7, None),
        (100.59, 3.92, 1.804),
        (-1020.662, 1.56, None),
        (-75.545, 2.5, 1.6727),  # 10
        (140.152, 1.45, None),
        (-263.618, 2.5, 1.64769),
        (382.905, 5.94, None),
        (380.579, 6.31, 1.834),
        (-72.136, d15, None),  # 15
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
