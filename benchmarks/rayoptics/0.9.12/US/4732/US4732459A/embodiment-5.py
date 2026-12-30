"""Camera lens, 11 elements, 400 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d13, d22
    1: (1e10, 86.847, 18.449, 111.614113),
    2: (3653.7418, 100.347, 4.949, 111.258299),
}


def rows(d8, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (366.543, 15.0, 1.49782),  # 1
        (-644.512, 0.0, None),
        (213.552, 21.0, 1.49782),
        (-441.81, 5.0, None),
        (-394.853, 4.8, 1.7495),  # 5
        (432.18, 1.3, None),
        (156.381, 14.0, 1.49782),
        (1095.641, d8, None),
        (-46400.0, 7.0, 1.7847),
        (-139.436, 2.5, 1.6516),  # 10
        (128.33, 10.0, None),
        (-172.383, 3.5, 1.5168),
        (104.035, d13, None),
        (487.163, 1.5, 1.67163),
        (98.542, 10.0, 1.59319),  # 15
        (-100.861, 25.5, None),
        (0.0, 2.0, 1.5168),
        (0.0, 7.7, None),
        (-161.289, 2.8, 1.78797),
        (-458.625, 1.0, None),  # 20
        (609.162, 5.7, 1.53172),
        (-191.968, d22, None),  # 22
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
out["m_2"] = magnification(lens)
print(json.dumps(out))
