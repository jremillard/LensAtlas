"""Projection zoom lens with an image inside, 23 elements, 1 to 1.7 mm, f/2 to 2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.05  # no value depends on it

POSITIONS = {  # d22, d29, d31, d39, d41
    1: (7.0, 8.61, 0.11, 2.12, 1.67),
    2: (7.78, 4.32, 0.82, 1.36, 5.24),
    3: (8.48, 1.7, 0.95, 0.28, 8.12),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.86562326, -0.02469260251971, 0.04835257716511, -0.01185839284652, -0.001243469334833, 0.001005632385034, -7.625315890912e-05, -3.805589013108e-05, 7.294945444903e-06, 5.152873699224e-07, -2.393114748042e-07, 7.04292484651e-09, 3.770456654668e-09, -3.289566219527e-10, -2.465787614414e-11, 4.072776810336e-12, -2.061972556116e-14, -1.765340195683e-14, 7.046481384408e-16),
    2: (-0.58505201, -0.01578798615842, 0.02714622761074, -9.628464746713e-05, -0.003234815309111, 0.0004747975972453, 0.0001306199805396, -2.791306805025e-05, -4.108907042915e-06, 1.130464202084e-06, 6.540108376477e-08, -2.677767023931e-08, -5.291755492941e-10, 4.297815218409e-10, -6.438073413297e-12, -3.725292201682e-12, 1.338975362919e-13, 1.516329136853e-14, -8.1952581566e-16),
    17: (0.0, -0.002178719411121, 0.01357062303123, 9.880110959183e-06, -0.003704958256788, 0.002702136515647, 8.599781756034e-05, -0.0008056573893219, 0.0001444248867815, 0.000132140028118, -4.392749162597e-05, -9.387830962813e-06, 5.155115401098e-06, 1.10504734766e-07, -2.790777014878e-07, 1.793443197519e-08, 5.961155113319e-09, -6.29866815972e-10, -1.120633144872e-11),
    18: (0.0, 0.004410887061653, 4.281982317448e-05, 0.01371156372682, -0.007128460006327, -0.000714630584862, 0.002692363046987, -0.0007755248703377, -0.0003765803645595, 0.0002337384073169, 5.720324826306e-08, -2.453094129934e-05, 3.924083095456e-06, 9.582809658166e-07, -2.944252263445e-07, -6.381438042911e-11, 6.498587498284e-09, -5.387144068961e-10, 8.279664835979e-13),
}  # fmt: skip


def rows(d22, d29, d31, d39, d41):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (-3.3188, 0.9998, 1.53158),  # 1
        (-5.5047, 0.83, None),
        (15.6682, 0.3127, 1.60311),
        (3.4596, 1.0972, None),
        (6.317, 0.2999, 1.58913),  # 5
        (2.5247, 1.8485, None),
        (-26.7653, 2.2221, 1.80518),
        (-11.6982, 1.3708, None),
        (-13.4549, 2.6662, 1.80809),
        (-5.423, 0.7012, None),  # 10
        (11.2063, 1.9115, 1.43875),
        (-4.6487, 0.2443, 1.84666),
        (-6.6346, 0.0445, None),
        (39.3489, 0.2443, 1.84666),
        (4.5391, 2.4093, 1.497),  # 15
        (-9.7022, 1.023, None),
        (-5.0527, 1.1324, 1.51007),
        (-4.1474, 2.3512, None),
        (8.4822, 2.6683, 1.7725),
        (-23.9302, 0.6082, None),  # 20
        (-12.4171, 0.2666, 1.80518),
        (-69.4243, d22, None),
        (-7.172, 0.3333, 1.48749),
        (20.0426, 0.702, None),
        (637.8241, 2.3891, 1.78472),  # 25
        (-8.7613, 0.1818, None),
        (8.7296, 3.2784, 1.8),
        (-10.0996, 0.8886, 1.80518),
        (8.2334, d29, None),
        (12.9537, 0.889, 1.7725),  # 30
        (-33.7486, d31, None),
        (4.6054, 1.2283, 1.804),
        (-19.6917, 0.2868, 1.64769),
        (2.9766, 1.6916, None),
        (0.0, 0.9413, None),  # 35
        (-3.0396, 0.417, 1.85478),
        (-64.5688, 0.0445, None),
        (-3399.263, 1.0302, 1.53775),
        (-3.4574, d39, None),
        (18.2799, 1.0408, 1.497),  # 40
        (-11.681, d41, None),
        (11.8555, 1.0117, 1.89286),
        (-63.5324, 2.2219, None),
        (0.0, 5.5548, 1.51633),
        (0.0, 0.1111, None),  # 45
        (0.0, 0.6666, 1.48749),
        (0.0, 0.0329, None),  # 47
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
