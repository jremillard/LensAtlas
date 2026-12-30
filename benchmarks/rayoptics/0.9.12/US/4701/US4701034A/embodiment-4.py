"""Zoom lens, 13 elements, 14 to 42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12, d25
    1: (0.6, 13.0418, 4.5289, 23.278079),
    2: (8.638, 5.272, 4.243, 23.292564),
    3: (14.534, 2.789, 0.854, 23.264302),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (83.0383, 1.16, 1.80518),  # 1
        (29.14, 7.3, 1.62012),
        (-253.15, 0.17, None),
        (28.6874, 5.6, 1.62012),
        (210.2929, d5, None),  # 5
        (30.363, 1.04, 1.734),
        (11.3638, 3.95, None),
        (-21.4761, 1.04, 1.6935),
        (17.0207, 3.1, 1.84666),
        (1069.1825, d10, None),  # 10
        (-14.1675, 1.0, 1.6968),
        (-36.27, d12, None),
        (55.6389, 2.6729, 1.7495),
        (-31.9536, 0.6353, None),
        (0.0, 2.0, None),  # 15
        (21.0858, 5.0173, 1.6935),
        (-708.965, 0.8, None),
        (-27.0343, 1.4021, 1.84666),
        (19.195, 1.9053, None),
        (45.3739, 3.0, 1.56873),  # 20
        (-24.8871, 6.676, None),
        (-119.5541, 3.6491, 1.48749),
        (-20.375, 0.1342, None),
        (28.5509, 3.3004, 1.48749),
        (-144.4908, d25, None),  # 25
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
