"""Zoom lens, 14 elements, 61.5 to 175.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d24, d28
    1: (6.141, 35.273, 5.746, 53.678704),
    2: (27.191, 19.392, 11.362, 53.69436),
    3: (42.078, 2.137, 18.072, 53.728592),
}


def rows(d6, d14, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (109.68, 2.5, 1.78472),  # 1
        (56.36, 2.0, None),
        (59.15, 6.0, 1.56873),
        (195.29, 0.15, None),
        (55.98, 4.7, 1.56965),  # 5
        (253.84, d6, None),
        (-377.57, 3.8, 1.6228),
        (-68.13, 0.12, None),
        (54.53, 1.48, 1.7859),
        (27.34, 5.6, None),  # 10
        (-25.31, 1.48, 1.7725),
        (55.99, 1.2, None),
        (64.98, 4.1, 1.84666),
        (-119.67, d14, None),
        (-396.99, 3.8, 1.48749),  # 15
        (-44.98, 0.12, None),
        (85.66, 3.0, 1.48749),
        (-207.78, 0.12, None),
        (21.78, 6.45, 1.48749),
        (48.17, 5.2, None),  # 20
        (-3970.3, 1.8, 1.78472),
        (24.03, 2.2, None),
        (41.78, 4.5, 1.64769),
        (-72.94, d24, None),
        (1192.6, 4.0, 1.5927),  # 25
        (-168.94, 3.0, None),
        (-42.25, 2.0, 1.7725),
        (-127.95, d28, None),  # 28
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
