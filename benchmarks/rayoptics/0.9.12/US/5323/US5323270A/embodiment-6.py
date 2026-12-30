"""Camera lens, 10 elements, 294 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d19
    1: (1e10, 3.882, 16.8091, 78.326929),
    2: (2423.9264, 14.7729, 5.9181, 78.327089),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (157.463, 12.2, 1.49782),  # 1
        (-1682.641, 0.1, None),
        (98.632, 19.3, 1.49782),
        (-387.044, 1.0, None),
        (-401.055, 4.6, 1.7495),  # 5
        (300.368, 39.6, None),
        (84.165, 3.1, 1.76684),
        (46.165, 12.5, 1.4645),
        (219.377, d9, None),
        (158.047, 8.4, 1.6727),  # 10
        (-91.089, 2.3, 1.50137),
        (62.149, 6.31, None),
        (-103.795, 2.3, 1.58267),
        (65.621, d14, None),
        (112.522, 8.2, 1.51823),  # 15
        (-64.444, 2.2, 1.77279),
        (-96.198, 35.0, None),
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
