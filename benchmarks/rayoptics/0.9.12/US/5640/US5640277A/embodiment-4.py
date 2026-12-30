"""Camera lens, 9 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d16
    1: (1e10, 17.7998, 1.0995),
    2: (836.06, 6.9879, 11.9115),
}


def rows(d6, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (56.1186, 11.0, 1.603),  # 1
        (373.2313, 0.1, None),
        (41.403, 8.1, 1.80411),
        (68.827, 4.65, None),
        (102.4853, 2.4, 1.71736),  # 5
        (28.4811, d6, None),
        (43.8059, 4.7, 1.79631),
        (219.1563, 2.45, None),
        (-95.3469, 1.8, 1.64831),
        (41.2488, 4.2, None),  # 10
        (0.0, 3.6, None),
        (-47.7389, 1.9, 1.6727),
        (75.2626, 9.1, 1.86994),
        (-55.7112, 0.1, None),
        (92.9367, 4.0, 1.78797),  # 15
        (-180.9529, d16, None),
        (-299.1767, 2.0, 1.77279),
        (-226.3008, 38.1197, None),  # 18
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
