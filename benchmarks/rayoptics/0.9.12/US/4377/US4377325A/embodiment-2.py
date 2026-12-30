"""Zoom lens, 10 elements, 102.58 to 193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d17
    1: (4.714, 37.563, 3.119, 105.21697),
    2: (25.789, 16.489, 24.193, 104.980466),
    3: (40.924, 1.353, 39.328, 104.994903),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (105.22, 8.27, 1.6935),  # 1
        (-116.871, 2.56, 1.6727),
        (294.901, d3, None),
        (459.551, 1.58, 1.47069),
        (55.4, 5.29, None),  # 5
        (-49.782, 1.49, 1.56873),
        (68.045, 6.33, 1.6398),
        (-157.932, d8, None),
        (100.383, 1.51, 1.80518),
        (45.145, 8.13, 1.64328),  # 10
        (-90.856, d11, None),
        (51.818, 4.54, 1.6935),
        (127.254, 7.1, None),
        (-283.406, 2.78, 1.59551),
        (53.47, 8.59, None),  # 15
        (361.809, 6.61, 1.6935),
        (-161.703, d17, None),  # 17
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
