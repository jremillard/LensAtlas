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
    1: (8.01, 6.28, 39.32, 0.0267),
    2: (0.96, 11.34, 41.31, 0.0267),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.81835923, -0.00032907002, 0.00013407467, -5.2147692e-06, -6.8258706e-08, 9.5236293e-09, -1.302767e-10, -7.0167724e-12, 2.2586853e-13, 1.3588532e-15, -1.4052287e-16, 9.7724142e-19, 4.0615983e-20, -6.3205135e-22, -4.2959072e-24, 1.3859018e-25, -2.8294093e-28, -1.0914185e-29, 6.7719646e-32),
    2: (-0.08751625, -3.2102275e-05, 5.9360715e-05, 4.8391932e-07, -2.0332887e-07, 3.5355079e-09, 2.3284095e-10, -6.7791415e-12, -1.5302879e-13, 6.7060751e-15, 3.6470034e-17, -3.5171955e-18, 7.4699393e-21, 1.0531716e-21, -6.9989123e-24, -1.63e-25, 1.5380036e-27, 1.0515582e-29, -1.1955531e-31),
    21: (0.0, -0.00011451863, 3.2426511e-05, -1.0848038e-06, -1.9583333e-07, 2.4005054e-08, -6.8789495e-10, -3.7890773e-11, 2.1346002e-12, 5.3737594e-14, -4.5431537e-15, -1.9724367e-17, 4.8317227e-18, -1.1052839e-20, -2.9437283e-21, 1.2622318e-23, 9.4097066e-25, -2.5650597e-27, -1.3484953e-28),
    22: (0.0, -3.1275295e-05, 1.9657506e-05, 8.2883073e-07, -1.9073492e-07, 1.0107983e-08, 1.8116416e-10, -3.840098e-11, 6.8197347e-13, 5.9697187e-14, -2.0547113e-15, -4.6123843e-17, 2.3892916e-18, 1.7338513e-20, -1.4348746e-21, -2.4522782e-24, 4.4322202e-25, -2.8680892e-29, -5.616806e-29),
}  # fmt: skip


def rows(d31, d33, d39, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-26.5419, 4.4999, 1.53097),  # 1
        (-58.8569, 12.3907, None),
        (103.3005, 1.9991, 1.91082),
        (27.7503, 8.8653, None),
        (52.7, 1.5, 1.804),  # 5
        (23.6826, 22.8114, None),
        (-33.9122, 3.2592, 1.7888),
        (-30.4462, 5.1537, None),
        (-27.8562, 5.0438, 1.71299),
        (-41.3529, 7.9952, None),  # 10
        (-32.1152, 4.5682, 1.62299),
        (-29.162, 0.4991, None),
        (196.3512, 4.6268, 1.80809),
        (-199.3536, 57.0001, None),
        (71.419, 11.1536, 1.497),  # 15
        (-123.8423, 17.843, None),
        (74.172, 14.9585, 1.60311),
        (-49.17, 1.3995, 1.84666),
        (38.9147, 14.7375, 1.497),
        (-96.6568, 13.7626, None),  # 20
        (-78.5681, 7.9997, 1.51633),
        (-49.9998, 28.6074, None),
        (191.4998, 8.8537, 1.80518),
        (-228.4771, 119.7207, None),
        (288.9569, 12.6492, 1.804),  # 25
        (-119.4161, 14.7003, None),
        (-58.8035, 10.9739, 1.5927),
        (3605.1093, 16.9993, 1.72916),
        (-74.9311, 81.9994, None),
        (-56.2134, 1.8727, 1.8061),  # 30
        (-93.986, d31, None),
        (259.394, 3.8639, 1.60311),
        (-139.8933, d33, None),
        (-60.4527, 1.0005, 1.7888),
        (83.6088, 0.0832, None),  # 35
        (87.1296, 6.2753, 1.53775),
        (-86.5927, 0.2004, None),
        (107.8251, 6.7513, 1.497),
        (-81.0408, d39, None),
        (76.3953, 5.8889, 1.94595),  # 40
        (435.5606, 0.4088, None),
        (240.089, 3.6796, 1.59522),
        (0.0, 21.0, None),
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
