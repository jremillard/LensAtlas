"""Camera lens, 11 elements, 300 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d13, d19
    1: (1e10, 78.913, 23.602, 110.036812),
    2: (3224.39682, 95.713, 6.802, 110.166774),
}


def rows(d8, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (396.963, 15.0, 1.62041),  # 1
        (-856.209, 0.4, None),
        (169.663, 25.0, 1.49782),
        (-848.7, 2.35, None),
        (-708.0, 5.0, 1.75692),  # 5
        (295.194, 1.4, None),
        (171.269, 16.0, 1.49782),
        (686.191, d8, None),
        (1756.745, 10.0, 1.79504),
        (-140.24, 3.0, 1.51454),  # 10
        (138.77, 9.626, None),
        (-165.595, 3.95, 1.58913),
        (87.786, d13, None),
        (628.332, 1.5, 1.68893),
        (130.0, 7.0, 1.6935),  # 15
        (-727.144, 2.0, None),
        (254.899, 2.35, 1.69895),
        (127.0, 8.5, 1.6968),
        (-169.604, d19, None),  # 19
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
