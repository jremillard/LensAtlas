"""Zoom lens, 21 elements, 8 to 160 mm, f/1.65 to 2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 22
EPD = 0.4  # no value depends on it

POSITIONS = {  # d10, d18, d21, d42
    1: (0.944, 55.218, 6.514, -2.4e-05),
    2: (54.595, 7.177, 0.905, -0.00838),
}


def rows(d10, d18, d21, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-167.933, 2.506, 1.81264),  # 1
        (205.525, 5.917, None),
        (0.0, 8.182, 1.43496),
        (-123.571, 0.116, None),
        (284.452, 7.902, 1.43496),  # 5
        (-212.171, 7.497, None),
        (124.045, 9.502, 1.57098),
        (-302.956, 0.116, None),
        (64.461, 6.206, 1.82016),
        (130.958, d10, None),  # 10
        (54.496, 0.771, 1.83932),
        (14.181, 6.852, None),
        (-61.901, 0.771, 1.83945),
        (40.862, 1.368, None),
        (25.631, 4.732, 1.85501),  # 15
        (-49.18, 0.665, None),
        (-32.185, 0.771, 1.7762),
        (79.6, d18, None),
        (-27.304, 0.771, 1.75843),
        (41.637, 2.39, 1.85501),  # 20
        (0.0, d21, None),
        (0.0, 1.706, None),
        (213.835, 4.828, 1.52033),
        (-34.837, 0.116, None),
        (153.522, 3.267, 1.59143),  # 25
        (-2088.371, 0.116, None),
        (51.765, 7.016, 1.52033),
        (-36.176, 1.205, 1.8081),
        (-518.539, 32.938, None),
        (49.07, 4.655, 1.51825),  # 30
        (-82.602, 0.116, None),
        (34.236, 6.18, 1.48914),
        (-41.312, 1.253, 1.83945),
        (21.22, 3.442, None),
        (31.261, 8.163, 1.51825),  # 35
        (-22.118, 1.205, 1.83945),
        (-94.916, 0.116, None),
        (84.626, 6.426, 1.48914),
        (-26.108, 10.665, None),
        (0.0, 33.0, 1.58565),  # 40
        (0.0, 13.2, 1.51825),
        (0.0, d42, None),  # 42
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
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
