"""Telephoto lens, 12 elements, 134.4 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (73.37, 7.5, 1.51633),  # 1
    (-222.89, 0.2, None),
    (61.87, 6.0, 1.51633),
    (909.3, 1.5, None),
    (-315.45, 2.0, 1.80518),  # 5
    (91.94, 0.2, None),
    (61.86, 4.5, 1.51633),
    (354.65, 20.0, None),
    (236.29, 3.0, 1.80518),
    (-72.5, 1.5, 1.7725),  # 10
    (43.0, 13.0, None),
    (235.58, 3.5, 1.76182),
    (-36.42, 1.3, 1.51742),
    (68.66, 1.5, None),
    (-91.17, 1.3, 1.7725),  # 15
    (46.32, 3.0, None),
    (124.54, 3.0, 1.7725),
    (-105.77, 0.2, None),
    (53.64, 5.5, 1.7725),
    (-33.65, 1.3, 1.80518),  # 20
    (500.8, 50.296705, None),  # 21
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
