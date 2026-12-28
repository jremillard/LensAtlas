"""US12332410B2/embodiment-7: miniature camera lens, 10 elements, 8.67 mm, f/1.95. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.67 / 1.95
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.89, None),  # 1: stop
    (3.135, 1.114, (1.545, 56.1)),
    (11.853, 0.051, None),
    (10.876, 0.31, (1.686, 18.4)),
    (6.372, 0.398, None),  # 5
    (8.864, 0.32, (1.686, 18.4)),
    (8.944, 0.299, None),
    (-133.508, 0.58, (1.544, 56)),
    (-8.747, 0.08, None),
    (-6.288, 0.39, (1.639, 23.5)),  # 10
    (-10.658, 0.08, None),
    (-18.294, 0.36, (1.66, 20.4)),
    (-27.996, 0.555, None),
    (7.393, 0.457, (1.639, 23.5)),
    (9.365, -0.6, None),  # 15
    (0.0, 1.542, None),
    (6.618, 0.52, (1.587, 28.3)),
    (4.481, 0.085, None),
    (4.165, 0.64, (1.544, 56)),
    (6.995, 0.996, None),  # 20
    (-18.539, 0.7, (1.534, 56)),
    (6.502, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2973, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.626989, 2.99267e-03, 1.707045e-04, -4.899034e-05, 6.924575e-05, -3.101836e-05, 6.244281e-06, -5.58964e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-47.8842, 1.123821e-03, 8.318621e-04, -9.294563e-05, -1.609479e-04, 7.54867e-05, -1.456749e-05, 9.749482e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-27.6112, 2.499729e-03, 1.342442e-03, 3.26676e-04, -4.403316e-04, 1.840694e-04, -3.260742e-05, 2.224e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (3.15637, -4.784871e-04, 2.73417e-04, 8.678641e-04, -6.268354e-04, 2.441336e-04, -4.207378e-05, 3.288269e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (2.6653, -1.386575e-02, -2.095305e-03, 1.926101e-03, -1.068346e-03, 4.495786e-04, -8.466934e-05, 5.734755e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-9.73178, -8.553952e-03, -4.152412e-03, 3.385068e-03, -1.744576e-03, 6.464914e-04, -1.085749e-04, 6.523199e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (90.0, 3.299816e-04, -7.234066e-03, 5.482742e-03, -3.642004e-03, 1.490748e-03, -3.609246e-04, 5.124967e-05, -3.355564e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (7.96893, 1.725255e-02, -3.435794e-02, 2.894053e-02, -1.404562e-02, 3.913951e-03, -5.634103e-04, 8.381317e-06, 9.917999e-06, -1.075665e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.690583e-02, -3.728699e-02, 4.136874e-02, -4.095176e-02, 4.23577e-02, -3.666582e-02, 2.290651e-02, -9.985685e-03, 3.011237e-03, -6.165694e-04, 8.192934e-05, -6.38271e-06, 2.220368e-07, -7.714581e-11),
    11: (0.0, 4.234074e-03, -6.475234e-03, 3.142631e-03, -2.340307e-03, 3.644577e-03, -3.779079e-03, 2.311586e-03, -8.920713e-04, 2.263955e-04, -3.800815e-05, 4.081024e-06, -2.543209e-07, 7.007108e-09, -7.581188e-13),
    12: (8.62658, -6.881423e-03, 7.228348e-03, -1.237684e-02, 9.55605e-03, -4.614888e-03, 1.395941e-03, -2.480085e-04, 2.340743e-05, -9.023392e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-2.34778, -1.173574e-02, 4.449704e-03, -4.193363e-03, 2.13204e-03, -7.178326e-04, 1.633113e-04, -2.30597e-05, 1.799768e-06, -5.928434e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -1.749826e-02, 9.290122e-04, 1.625496e-03, -1.586567e-03, 6.725217e-04, -1.696862e-04, 2.661285e-05, -2.556606e-06, 1.430862e-07, -4.637375e-09, 1.49369e-10, -6.878095e-12, 1.427042e-13, 0.0),
    15: (0.0, -1.890275e-02, 1.831013e-03, 8.949173e-04, -8.597761e-04, 3.09049e-04, -6.407468e-05, 8.146121e-06, -6.201422e-07, 2.58226e-08, -4.493964e-10, -1.442132e-13, 0.0, 0.0, 0.0),
    17: (0.0, -1.243486e-02, -1.386821e-03, -1.792202e-04, 3.33215e-04, -1.343277e-04, 2.893074e-05, -3.747338e-06, 3.006232e-07, -1.463858e-08, 3.97866e-10, -4.731768e-12, 6.066154e-15, -1.209413e-16, 1.088556e-18),
    18: (-9.04146, -8.605956e-03, -1.858252e-03, 6.413181e-04, -7.761374e-05, -1.038677e-06, 1.569454e-06, -2.207653e-07, 1.590832e-08, -6.546796e-10, 1.461987e-11, -1.377977e-13, 0.0, 0.0, 0.0),
    19: (-1.19793, -3.308647e-02, 3.398592e-03, 3.643203e-04, -1.662866e-04, 2.359823e-05, -1.89544e-06, 9.724898e-08, -3.312222e-09, 7.475882e-11, -1.074625e-12, 8.883435e-15, -3.195799e-17, 0.0, 0.0),
    20: (-0.0573245, -2.138098e-02, 7.884538e-04, 9.122518e-04, -2.702842e-04, 4.075546e-05, -3.997724e-06, 2.745963e-07, -1.350606e-08, 4.738687e-10, -1.157037e-11, 1.865578e-13, -1.783023e-15, 7.638887e-18, 0.0),
    21: (0.75133, -3.110637e-02, 3.853288e-03, 1.579642e-04, -9.160913e-05, 1.19537e-05, -9.033711e-07, 4.557602e-08, -1.60871e-09, 4.013795e-11, -6.966709e-13, 8.022902e-15, -5.517664e-17, 1.716028e-19, 0.0),
    22: (-0.826452, -2.829706e-02, 4.63226e-03, -5.524901e-04, 5.020718e-05, -3.681535e-06, 2.193e-07, -1.031663e-08, 3.685539e-10, -9.601189e-12, 1.744372e-13, -2.07761e-15, 1.4509e-17, -4.489793e-20, 0.0),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 17,
    9: 19,
    10: 21,
}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
