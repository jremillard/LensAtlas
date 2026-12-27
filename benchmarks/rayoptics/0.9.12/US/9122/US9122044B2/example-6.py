"""US9122044B2/example-6: zoom lens, 13 elements, 18.94 to 54.55 mm, f/3.65 to 5.54. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d22, d26
    1: (18.94, 3.65, 0.67, 13.02, 3.8, 2.7, 2.450171),
    2: (32.14, 4.51, 12.57, 7.07, 2.39, 13.41, 2.452103),
    3: (54.55, 5.54, 24.81, 2.7, 4.71, 23.8, 2.446809),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 7.3136356e-04, -3.9673281e-04, 1.22527e-04, -1.4345667e-05, 5.5492575e-08, 5.3667593e-08, 2.8950568e-09, -7.8923294e-11, -1.9208659e-11, -1.6352392e-12, -3.3489991e-14, -3.9605396e-15, -9.184055e-16, -7.6099044e-17, -1.620891e-17, 5.6124077e-18, 6.4459778e-19, -6.7618371e-20),
    7: (0.0, 2.5864349e-04, -1.342969e-04, 4.1994909e-05, -2.1746496e-06, -7.300219e-07, 9.1972965e-09, 8.6427781e-09, 6.6011681e-10, -2.5521062e-11, -1.1351784e-11, -1.2245975e-12, -1.3056626e-14, 1.2102633e-14, 1.9910283e-15, 1.0141347e-16, -1.7217616e-17, -3.0605258e-18, 2.2938948e-19),
    11: (0.0, 4.2196674e-05, 3.8549245e-05, 4.6272223e-05, -7.6838294e-06, -1.7738288e-06, 9.2535049e-07, -1.0316452e-07, 2.4428644e-09, -9.8908938e-10, 1.327332e-11, 3.1493743e-11, 3.7353639e-12, -3.3452353e-13, -7.6635537e-14, -1.5164519e-14, 2.162394e-16, 5.9771872e-16, -4.2110104e-17),
    12: (0.0, 5.7465457e-05, 2.8419913e-04, -4.485784e-05, 2.897414e-05, -5.7689128e-06, 2.7108821e-07, -7.5476921e-09, 1.9720962e-08, -3.2084219e-10, -4.9626428e-10, -7.191032e-11, 7.311035e-12, 6.0574851e-12, -8.061643e-13, -1.7682159e-14, -1.1328485e-15, 1.3697099e-15, -8.3258316e-17),
    16: (0.0, 6.1182488e-05, 1.9312406e-04, -2.153037e-05, 6.729772e-07, 5.255374e-08, 6.8947577e-10, -8.4197491e-11, -1.8153279e-11, -3.0560522e-12, -5.6968159e-13, -9.9127475e-14, 4.0504185e-15, -3.7499312e-15, 1.5245891e-15, 8.8549751e-16, 1.261972e-16, -7.847616e-18, 9.0962462e-18),
    17: (0.0, 2.9041543e-04, 1.2776016e-04, -1.6254849e-05, 8.7548227e-07, -9.0865999e-09, -4.1300182e-10, 4.6863329e-13, -5.4442007e-13, -6.9629279e-13, -2.6920729e-13, -6.0905945e-14, -2.0186753e-14, -2.0060271e-15, -1.0303054e-15, 2.6896611e-16, 1.343452e-16, 4.7281427e-18, -4.0683929e-19),
}  # fmt: skip


def rows(d3, d9, d17, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.0807, 1.36, (1.92286, 18.9)),  # 1
        (39.7599, 5.85, (1.83481, 42.73)),
        (434.7079, d3, None),
        (144.1978, 1.0, (1.61772, 49.81)),
        (9.4875, 5.1, None),  # 5
        (-168.7218, 1.05, (1.69098, 52.95)),
        (27.6918, 0.79, None),
        (18.0991, 2.3, (1.92286, 18.9)),
        (39.0441, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (12.9099, 2.89, (1.80348, 40.44)),
        (48.0334, 1.45, None),
        (-785.6898, 0.71, (1.8, 29.84)),
        (12.0133, 4.0, (1.497, 81.54)),
        (-11.3236, 2.2, None),  # 15
        (-30.5726, 1.0, (1.58313, 59.46)),
        (40.0128, d17, None),
        (37.7249, 2.7, (1.79952, 42.22)),
        (-48.0756, 2.8, None),
        (-35.9781, 0.81, (1.79952, 42.22)),  # 20
        (18.0015, 3.85, (1.58313, 59.38)),
        (-448.3441, d22, None),
        (62.7747, 3.6, (1.834, 37.16)),
        (-302.409, 11.83, None),
        (0.0, 2.85, (1.54763, 54.98)),  # 25
        (0.0, d26, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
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
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
