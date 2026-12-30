"""Camera lens, 10 elements, 392.3 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d13, d19
    1: (1e10, 40.1391, 29.1828, 152.904689),
    2: (3159.0217, 53.3498, 15.9721, 152.904291),
}


def rows(d8, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (154.626, 17.0, 1.49782),  # 1
        (-450.322, 0.1, None),
        (155.975, 16.6, 1.49782),
        (-1200.804, 10.1, None),
        (-343.155, 5.2, 1.75692),  # 5
        (365.182, 30.6654, None),
        (556.699, 3.5, 1.49782),
        (-2128.032, d8, None),
        (-550.0, 5.7, 1.79504),
        (-74.26, 2.5, 1.6935),  # 10
        (500.868, 3.8, None),
        (-215.246, 2.5, 1.6935),
        (88.051, d13, None),
        (-395.116, 7.6, 1.49782),
        (-59.883, 2.5, None),  # 15
        (-63.588, 2.3, 1.80458),
        (-99.507, 2.6, None),
        (-404.339, 5.4, 1.74),
        (-130.987, d19, None),  # 19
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
