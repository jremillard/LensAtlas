"""Zoom lens, 13 elements, 38.789 to 134.303 mm, f/4.1 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d13, d17, d22
    1: (2.2273, 10.8513, 3.7674, 7.5349, 15.11744),
    2: (8.041, 4.6265, 6.5729, 4.7295, 33.50728),
    3: (14.2816, 1.2558, 8.7907, 2.5116, 59.85549),
}


def rows(d3, d8, d13, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (87.6549, 1.38, 1.86074),  # 1
        (39.2015, 4.4, 1.5186),
        (-62.7175, d3, None),
        (-45.903, 1.26, 1.713),
        (19.5941, 3.27, 1.80458),  # 5
        (178.9901, 1.51, None),
        (-22.5805, 1.26, 1.79668),
        (-73.6686, d8, None),
        (79.3709, 1.88, 1.58913),
        (-67.2061, 0.13, None),  # 10
        (20.4984, 2.51, 1.58913),
        (-49.3638, 1.26, 1.80384),
        (-153.4973, d13, None),
        (0.0, 1.88, None),
        (34.0595, 2.51, 1.51835),  # 15
        (-18.5751, 1.26, 1.80518),
        (-76.0016, d17, None),
        (-67.5899, 2.89, 1.80518),
        (-16.301, 1.26, 1.84042),
        (-92.0923, 4.63, None),  # 20
        (-11.0898, 1.51, 1.77279),
        (-22.1015, d22, None),  # 22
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
