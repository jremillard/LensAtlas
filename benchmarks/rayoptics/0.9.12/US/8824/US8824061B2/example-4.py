"""Zoom lens, 12 elements, 5.15 to 24.25 mm, f/4 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d15, d18, d23, d25, d27
    1: (0.3, 7.177, 5.418, 2.362, 6.483, 0.000214),
    2: (3.751, 3.726, 2.396, 2.487, 9.38, 0.000425),
    3: (6.436, 1.041, 1.184, 1.406, 11.673, 0.006124),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    7: (-3.32442, 0.00037877042, 6.090719e-05, 5.3251741e-05, 5.6832257e-06, -1.9218208e-06, -4.1674516e-07, -2.2350814e-08, 9.9958505e-09, 3.3101195e-09, 6.0489342e-10, -5.7909451e-11, -3.4864385e-11, -6.3681432e-12, 1.2428209e-12),
    8: (2.3286131, 0.00074327677, -0.00063291191, 0.00022611313, -1.3805425e-05, -3.8047424e-06, -4.7752927e-07, 1.6443066e-08, 2.8555688e-08, 7.508354e-09, 1.0292197e-09, -1.5752334e-10, -1.2941576e-10, -2.9568584e-11, 8.3084225e-12),
    14: (-26.5278811, 0.0012350185, 0.00029115709, 0.0033085945, -0.0025680426, 0.0006205352, 0.00039181008, -0.0003053402, 3.5864653e-05, 2.7335387e-05, -7.2902038e-06, 0.0, 0.0, 0.0, 0.0),
    15: (-26.0751464, -0.00033517469, 0.0009858111, -0.0032719417, 0.0030213684, -0.00090192224, -0.00031429948, 0.00015719458, 8.1535142e-05, -5.1096412e-05, 6.8473222e-06, 0.0, 0.0, 0.0, 0.0),
    17: (-5.0322114, 0.00015545582, 0.0010235952, -2.967345e-05, 1.6033067e-05, 2.6681513e-07, -9.0569175e-08, -8.4365451e-09, -3.6932459e-10, -1.7671561e-12, 1.2396868e-12, 0.0, 0.0, 0.0, 0.0),
    18: (-0.878861, -1.8801214e-05, -9.7302036e-05, 0.00010121496, -1.7941339e-05, 5.1352823e-06, 8.2895956e-07, 7.1057149e-08, 4.6499787e-09, 2.5907282e-10, 1.2907091e-11, 0.0, 0.0, 0.0, 0.0),
    22: (-0.7712912, 0.00092915646, -0.0035513275, 0.0014959163, -0.00053751254, 3.0070242e-05, 1.4540848e-05, 8.4681737e-06, -2.598171e-06, -1.2833413e-06, 3.5973279e-07, 0.0, 0.0, 0.0, 0.0),
    23: (-3.1035648, 0.0014874373, -0.0021831261, 0.001805531, -0.00046591447, -5.8966101e-05, 3.3262808e-05, 8.0836664e-06, 1.7344766e-06, -3.501547e-06, 6.6836215e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d15, d18, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-200.0, 0.7, 1.92286),  # 1
        (16.3201, 1.35, None),
        (0.0, 10.05, 1.7859),
        (0.0, 0.04, None),
        (0.0, 1.52, 1.603),  # 5
        (-19.0352, 0.1, None),
        (10.0322, 2.0, 1.5917),
        (-32.6657, d8, None),
        (-26.8505, 0.58, 1.883),
        (5.5232, 0.7, None),  # 10
        (26.9523, 2.0, 1.92286),
        (-5.7048, 0.52, 1.883),
        (9.662, 0.15, None),
        (11.1617, 0.87, 1.50957),
        (27.9489, d15, None),  # 15
        (0.0, 0.6, None),
        (7.3686, 1.2, 1.50957),
        (85.6465, d18, None),
        (5.1666, 3.72, 1.48749),
        (-115.3627, 0.55, 2.00069),  # 20
        (6.7515, 0.25, None),
        (5.4886, 2.04, 1.50957),
        (-8.4975, d23, None),
        (31.4176, 0.55, 1.883),
        (8.0, d25, None),  # 25
        (0.0, 0.83, 1.5168),
        (0.0, d27, None),  # 27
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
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
