"""US9007697B2/example-3: zoom lens, 5 elements, 10.56 to 39.8 mm, f/4.2 to 7.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (10.56, 4.2, 38.22, 4.54),
    2: (39.8, 7.29, 0.83, 32.03),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.5734894, 1.0032316e-03, -8.1057546e-05, 2.504268e-05, 2.9921605e-06, -1.1149005e-06, -7.2929416e-08, 2.0758191e-08, 4.7212173e-10, -2.0159843e-10, 7.855644e-12),
    2: (0.1005323, 3.3994625e-04, 4.859952e-04, -1.6109963e-04, 4.4035348e-05, -5.1375038e-06, -1.0636232e-07, 2.4173644e-08, 1.3201382e-09, 2.3962978e-10, -3.5327902e-11),
    4: (-1.3047225, 2.6383815e-04, -3.3692057e-04, 1.0014716e-04, -1.4124732e-05, -1.1167345e-07, 1.7826466e-07, -1.2396842e-09, -8.0134068e-10, -1.497479e-10, 1.471172e-11),
    6: (-6.728298, -1.8371353e-04, 9.0704795e-04, -1.9611979e-04, 3.0493914e-05, 2.2797495e-06, -4.1298096e-07, -3.2870401e-07, 5.1216116e-08, 0.0, 0.0),
    8: (-0.8995791, 1.8866142e-04, 1.018596e-04, 1.7580256e-04, -4.5821573e-05, -9.2026036e-06, 7.2496582e-07, 1.0776877e-06, -1.4825265e-07, 0.0, 0.0),
    9: (-1.9433058, 2.0665075e-05, 6.4123511e-04, 7.7402734e-05, -5.2740251e-05, -2.6103119e-06, 1.0486835e-06, 5.5087211e-07, -5.3392266e-08, 0.0, 0.0),
    10: (-2.9563947, 7.9279449e-04, -2.5537471e-04, -5.8357584e-07, -2.2595077e-06, -1.8902953e-06, -3.6905622e-07, -5.372233e-08, 8.755695e-08, 0.0, 0.0),
    11: (-3.5460405, 8.1883206e-04, -4.4408336e-04, 1.8249801e-05, -1.063501e-06, -1.5948402e-06, -1.3723835e-07, 4.0858764e-08, 2.7676528e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-254.1493, 2.34, (1.53389, 56)),  # 1
        (10.3588, 5.14, None),
        (19.0564, 2.8, (1.648, 20)),
        (26.6475, d4, None),
        (0.0, 2.03, None),  # 5: stop
        (11.0135, 4.15, (1.64, 47)),
        (-27.3956, 0.23, None),
        (-24.6348, 2.34, (1.63355, 23.6)),
        (24.9496, 4.67, None),
        (-18.8495, 2.02, (1.53389, 56)),  # 10
        (-12.5406, d11, None),
        (0.0, 1.25, (1.5168, 64.2)),
        (0.0, 16.95, None),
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
