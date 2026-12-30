"""Camera lens, 10 elements, 490 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d19
    1: (1e10, 7.5309, 15.9293, 116.170337),
    2: (4602.5662, 17.2611, 6.1991, 116.169803),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (179.425, 17.1, 1.49782),  # 1
        (-529.091, 0.3, None),
        (163.531, 14.1, 1.49782),
        (-2301.908, 3.5, None),
        (-721.003, 6.2, 1.7495),  # 5
        (333.98, 65.8, None),
        (129.628, 4.7, 1.6968),
        (58.509, 15.0, 1.59319),
        (230.175, d9, None),
        (-2322.024, 3.7, 1.5168),  # 10
        (118.408, 12.9, None),
        (-304.262, 5.5, 1.84666),
        (-90.946, 3.3, 1.6935),
        (136.918, d14, None),
        (437.377, 7.5, 1.49782),  # 15
        (-84.574, 4.0, 1.68893),
        (-117.15, 92.2, None),
        (0.0, 2.0, 1.5168),
        (0.0, d19, None),  # 19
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
out["bf_2"] = focus(lens)
print(json.dumps(out))
