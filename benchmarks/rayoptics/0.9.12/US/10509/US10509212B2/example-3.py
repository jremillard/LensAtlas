"""Projection lens with an image inside, 14 elements, 3.6 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-2.4998645, 0.0023762232, -6.114973e-05, -4.0116307e-06, 2.4771547e-07, 9.1950205e-10, -3.3186788e-10, 3.0641927e-12, 2.5714782e-13, -4.0005841e-15, -1.2380637e-16, 2.3372356e-18, 3.7671013e-20, -7.432338e-22, -7.0549813e-24, 1.2440029e-25, 7.4317618e-28, -8.588299e-30, -3.3744833e-32),
    2: (-1.009640016, 0.0026717237, -0.00012900063, 4.7996624e-05, -6.1716736e-06, 3.5731925e-07, -9.8779365e-09, 1.2429338e-10, 3.5288449e-13, -3.1843888e-13, 1.9336626e-14, -1.3385058e-16, -1.9096579e-17, 4.8428958e-19, -5.3780432e-23, 2.9586799e-23, -7.0855671e-24, 1.6294892e-25, -1.1603482e-27),
    15: (-1.10404666, -0.00034269866, 0.00014048146, -9.8948805e-06, 2.566618e-08, 2.2906814e-08, -6.0656628e-10, -3.3697665e-11, 1.179589e-12, 2.7703398e-14, -1.1547319e-15, -1.2665647e-17, 6.6038503e-19, 3.1038928e-21, -2.2243501e-22, -3.518577e-25, 4.0860778e-26, 1.0681142e-29, -3.1564791e-30),
    16: (0.4927654, -0.00025163964, 0.00011290776, -2.6930068e-06, -5.184259e-07, 3.6944288e-08, 5.269753e-10, -1.455984e-10, 2.6766407e-12, 2.6494214e-13, -9.5449401e-15, -2.5760154e-16, 1.3837823e-17, 1.3749127e-19, -1.0566164e-20, -3.7393883e-23, 4.1752703e-24, 3.8886791e-27, -6.7391314e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.1114, 5.5829, 1.53158),  # 1
    (-13.829, 4.1297, None),
    (71.3536, 1.9083, 1.741),
    (15.4106, 17.6055, None),
    (-33.0583, 5.6157, 1.62041),  # 5
    (34.2353, 7.889, None),
    (68.9951, 8.7488, 1.83481),
    (-50.9127, 5.036, None),
    (62.1366, 3.5521, 1.6779),
    (393.2083, 33.6664, None),  # 10
    (55.069, 17.7273, 1.59282),
    (-22.9498, 1.3001, 1.64769),
    (24.4061, 19.9654, 1.53775),
    (-63.4478, 4.4005, None),
    (-57.9178, 4.6103, 1.51007),  # 15
    (-30.8469, 28.3705, None),
    (76.5959, 12.4359, 1.84666),
    (300.8261, 172.6316, None),
    (130.245, 12.0, 1.691),
    (-197.5014, 90.001, None),  # 20
    (46.1134, 8.0101, 1.71299),
    (-30.9987, 1.0884, 1.84666),
    (108.0262, 26.4147, None),
    (47.851, 5.8238, 1.84666),
    (-165.852, 9.1, None),  # 25
    (0.0, 25.0, 1.51633),
    (0.0, 0.3210773, None),  # 27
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
