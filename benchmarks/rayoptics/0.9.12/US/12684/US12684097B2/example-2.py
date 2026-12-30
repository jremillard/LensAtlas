"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.39  # no value depends on it

POSITIONS = {  # d31, d33, d39, d45
    1: (9.27, 21.76, 39.29, 0.3946),
    2: (1.38, 27.84, 41.09, 0.3946),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.82924789, -0.00038153987, 0.00013465999, -5.0684148e-06, -7.061371e-08, 9.3237631e-09, -1.2562037e-10, -6.8698776e-12, 2.211438e-13, 1.3070004e-15, -1.3784709e-16, 9.7896493e-19, 3.9771896e-20, -6.2716629e-22, -4.1649483e-24, 1.3710921e-25, -2.8805427e-28, -1.0775755e-29, 6.7148903e-32),
    2: (-0.20243344, -4.882579e-05, 5.2896844e-05, 9.9287262e-07, -1.9935844e-07, 2.2986565e-09, 2.4802861e-10, -5.3778981e-12, -1.843509e-13, 5.8854176e-15, 6.1704474e-17, -3.2560277e-18, -3.5000977e-21, 1.0137645e-21, -4.3432887e-24, -1.6140103e-25, 1.1963454e-27, 1.0678355e-29, -1.0165133e-31),
    21: (0.0, -0.00011598454, 3.2549669e-05, -1.9853532e-06, -9.2997676e-08, 2.0326143e-08, -9.0016017e-10, -1.4954023e-11, 1.9771394e-12, 2.7546304e-15, -3.1304255e-15, 2.9676991e-17, 2.6517736e-18, -3.4029971e-20, -1.3411314e-21, 1.6488168e-23, 3.5874312e-25, -2.5873086e-27, -4.7242037e-29),
    22: (0.0, 4.7565174e-06, 9.9010938e-06, 1.5021564e-06, -2.163316e-07, 9.1538231e-09, 3.1044465e-10, -4.0121701e-11, 4.82428e-13, 6.6238921e-14, -1.9426496e-15, -5.4087361e-17, 2.4191194e-18, 2.2055948e-20, -1.5014651e-21, -3.8076285e-24, 4.7317502e-25, 1.1999775e-28, -6.0816402e-29),
}  # fmt: skip


def rows(d31, d33, d39, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-25.886, 5.5702, 1.53097),  # 1
        (-56.9468, 10.2053, None),
        (98.3142, 2.0, 1.91082),
        (28.4466, 8.9437, None),
        (52.6482, 1.4991, 1.804),  # 5
        (24.1203, 23.2346, None),
        (-38.5934, 3.356, 1.7888),
        (-34.1964, 5.4312, None),
        (-30.2654, 5.3041, 1.71299),
        (-44.7374, 8.0582, None),  # 10
        (-33.4157, 4.8131, 1.62299),
        (-30.4033, 0.5, None),
        (166.2165, 5.0987, 1.80809),
        (-186.2549, 56.9998, None),
        (74.5623, 12.9644, 1.497),  # 15
        (-86.1979, 4.1848, None),
        (80.334, 16.0091, 1.60311),
        (-47.8241, 1.3991, 1.84666),
        (39.1822, 12.6858, 1.497),
        (-285.7885, 11.3737, None),  # 20
        (-301.8152, 8.0, 1.51633),
        (-54.7402, 27.8739, None),
        (125.2689, 6.9328, 1.80518),
        (3422.6022, 128.3949, None),
        (182.7577, 12.5658, 1.804),  # 25
        (-158.4222, 19.3288, None),
        (-61.0117, 3.7407, 1.5927),
        (705.2417, 17.0009, 1.72916),
        (-75.0445, 72.7784, None),
        (-53.228, 1.466, 1.8061),  # 30
        (-89.8345, d31, None),
        (299.2987, 3.8724, 1.60311),
        (-158.0286, d33, None),
        (-59.9047, 0.9991, 1.7888),
        (83.2149, 0.1909, None),  # 35
        (90.2195, 7.0935, 1.59522),
        (-91.8303, 1.305, None),
        (95.8432, 8.4751, 1.497),
        (-83.067, d39, None),
        (95.7179, 3.2588, 1.59282),  # 40
        (117.6176, 0.2008, None),
        (74.2587, 6.698, 1.94595),
        (420.1185, 21.0, None),
        (0.0, 42.8, 1.51633),
        (0.0, d45, None),  # 45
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
