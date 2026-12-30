"""Camera lens, 9 elements, 100.48 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11
    1: (1e10, 0.806),
    2: (146.28, 40.806),
}


def rows(d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (62.504, 4.021, 1.804),  # 1
        (-9446.37, 0.15, None),
        (34.697, 3.307, 1.83481),
        (61.586, 4.849, None),
        (166.095, 1.5, 1.76182),  # 5
        (28.381, 9.331, None),
        (-27.285, 1.8, 1.74077),
        (-161.506, 4.939, 1.834),
        (-35.702, 0.15, None),
        (206.844, 3.7, 1.804),  # 10
        (-75.061, d11, None),
        (-392.189, 3.0, 1.84666),
        (-80.499, 3.717, None),
        (-79.786, 1.5, 1.883),
        (44.076, 13.382, None),  # 15
        (61.272, 4.799, 1.713),
        (-576.557, 53.772429, None),  # 17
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
