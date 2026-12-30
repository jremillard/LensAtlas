"""Camera lens, 9 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d16
    1: (1e10, 18.298, 1.098),
    2: (832.61, 7.169, 12.227),
}


def rows(d6, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (55.984, 10.6, 1.603),  # 1
        (404.122, 0.2, None),
        (41.018, 7.9, 1.80411),
        (70.927, 4.8, None),
        (105.324, 2.4, 1.71736),  # 5
        (27.947, d6, None),
        (48.41, 5.0, 1.80454),
        (238.0767, 2.3, None),
        (-79.238, 2.2, 1.64831),
        (45.331, 4.0, None),  # 10
        (0.0, 3.4, None),
        (-53.764, 2.0, 1.6727),
        (63.939, 9.0, 1.86994),
        (-58.112, 0.2, None),
        (96.39, 3.6, 1.78797),  # 15
        (-174.7209, d16, None),
        (-295.508, 2.0, 1.77279),
        (-214.278, 38.1155, None),  # 18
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
