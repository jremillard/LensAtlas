"""US9250427B2/example-6: zoom lens, 17 elements, 10 to 12.88 mm, f/1.9 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, object distance, d6, d8, d10, d14, d17, d28, d32
    1: (10.0, 1.9, 1e10, 9.0553, 7.0537, 14.3038, 19.0319, 10.2087, 1.5131, -0.000334),
    2: (13.0, 2.1, 1e10, 9.0553, 7.0537, 4.3023, 26.9289, 1.8907, 11.9356, 0.000174),
    3: (9.96, 1.9, 1300.0, 8.1053, 9.2478, 13.2858, 19.0319, 10.2087, 1.5131, -0.000336),
    4: (12.95, 2.1, 1300.0, 8.1053, 9.2478, 3.2843, 26.9289, 1.8907, 11.9356, 0.000172),
    5: (9.9, 1.9, 480.0, 6.8553, 12.0299, 12.1118, 19.0319, 10.2087, 1.5131, -0.000356),
    6: (12.88, 2.1, 480.0, 6.8553, 12.0299, 2.1103, 26.9289, 1.8907, 11.9356, 0.000138),
}

ASPHERES = {  # surface: K, A3, A4, ... A15
    1: (-0.9949739502, 1.6205349e-04, 5.0344494e-05, -2.0200306e-06, 1.1806986e-08, 9.5330638e-10, -1.4193559e-11, -2.31695e-13, 2.9141843e-15, 9.5518919e-17, -1.0955269e-18, 6.7460798e-23, -8.7008592e-24, -1.2550364e-25),
    2: (-11.158003, 2.1317353e-04, 3.1066395e-05, -1.0631587e-06, 1.923734e-09, 1.5638078e-10, -2.4445163e-12, 1.4951022e-13, 9.1955347e-17, -9.3236911e-17, 7.1487544e-19, -2.7372331e-22, -2.9133372e-24, 1.4236516e-24),
    18: (0.0, 0.0, 1.9123071e-05, 0.0, 6.5199965e-08, 0.0, 9.2214689e-10, 0.0, 2.0039591e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d8, d10, d14, d17, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-39.6177, 5.2981, (1.491, 57.58)),  # 1: stop
        (-66.4357, 9.8015, None),
        (109.1591, 2.0436, (1.63854, 55.38)),
        (20.4168, 12.057, None),
        (-35.9534, 1.5894, (1.801, 34.97)),  # 5
        (53.8519, d6, None),
        (-168.4445, 2.9594, (1.63854, 55.38)),
        (-64.5642, d8, None),
        (-38.0856, 3.4816, (1.51633, 64.14)),
        (-30.4579, d10, None),  # 10
        (217.0744, 5.0029, (1.7725, 49.6)),
        (-101.076, 0.2271, None),
        (37.28, 6.002, (1.744, 44.78)),
        (197.1748, d14, None),
        (-227.7873, 0.9915, (1.7725, 49.6)),  # 15
        (20.5151, 3.0124, (1.51633, 64.14)),
        (0.0, d17, None),
        (85.6933, 0.3027, (1.52516, 53.74)),
        (85.6933, 1.7408, (1.58144, 40.75)),
        (36.9182, 1.1126, None),  # 20
        (63.4716, 6.3729, (1.497, 81.54)),
        (-11.3501, 1.1353, (1.834, 37.16)),
        (-76.4976, 1.1504, None),
        (178.1314, 1.2943, (1.804, 46.58)),
        (33.3486, 6.3199, (1.48749, 70.23)),  # 25
        (-33.3486, 0.5449, None),
        (352.6566, 4.6548, (1.497, 81.54)),
        (-31.6839, d28, None),
        (49.5782, 4.8743, (1.63854, 55.38)),
        (-77.3962, 10.045, None),  # 30
        (0.0, 24.447, (1.51633, 64.14)),
        (0.0, d32, None),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
