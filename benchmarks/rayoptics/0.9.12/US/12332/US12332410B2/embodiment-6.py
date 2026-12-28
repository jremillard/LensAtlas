"""US12332410B2/embodiment-6: miniature camera lens, 10 elements, 8.71 mm, f/1.95. RayOptics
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
EPD = 8.71 / 1.95
HALF_FIELD = 43.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.8631, None),  # 1: stop
    (3.147, 1.1193, (1.545, 56.1)),
    (13.62, 0.05, None),
    (14.673, 0.31, (1.686, 18.4)),
    (6.732, 0.3534, None),  # 5
    (9.253, 0.32, (1.686, 18.4)),
    (10.078, 0.4064, None),
    (-45.335, 0.4279, (1.544, 56)),
    (-18.59, 0.0926, None),
    (-40.964, 0.36, (1.66, 20.4)),  # 10
    (559.146, 0.1448, None),
    (-43.553, 0.4403, (1.544, 56)),
    (-17.362, 0.6506, None),
    (6.517, 0.43, (1.639, 23.5)),
    (6.104, 0.7228, None),  # 15
    (6.329, 0.5565, (1.587, 28.3)),
    (5.993, -1.15, None),
    (0.0, 1.3009, None),
    (5.434, 0.64, (1.544, 56)),
    (8.373, 0.7351, None),  # 20
    (-25.644, 0.7, (1.534, 56)),
    (5.625, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.5243, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.6227097, 2.606686e-03, 6.253579e-04, -3.171959e-04, 1.58852e-04, -4.713911e-05, 7.72966e-06, -6.153129e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-44.82662, 1.40928e-03, 9.555067e-04, -3.613967e-04, 2.47854e-05, 8.132583e-06, -2.887153e-06, 2.168245e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-34.87214, 3.248108e-03, 1.312225e-03, 3.972865e-05, -2.129831e-04, 9.875455e-05, -1.807124e-05, 1.279777e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (3.877699, -5.683183e-04, 1.061911e-03, -2.425892e-04, 1.944104e-04, -7.649476e-05, 2.219069e-05, -2.146315e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (2.08435, -1.4423e-02, -1.080618e-03, 3.557039e-04, 1.835058e-04, -3.399397e-05, 3.535924e-06, -4.083563e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-6.332266, -8.841747e-03, -2.84613e-03, 2.112027e-03, -9.457157e-04, 4.236192e-04, -9.510002e-05, 8.39975e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (89.70068, 1.730705e-03, 1.25104e-03, -4.423597e-03, 2.436776e-03, -7.036319e-04, 1.077741e-04, -7.249562e-06, 9.384786e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (50.11799, -4.169803e-03, 2.096251e-02, -2.816847e-02, 2.115671e-02, -1.079839e-02, 3.688109e-03, -7.915834e-04, 9.556819e-05, -4.93498e-06, 0.0, 0.0, 0.0, 0.0),
    10: (37.3113, -1.863009e-02, 1.921127e-02, -2.320976e-02, 1.757567e-02, -9.003986e-03, 3.049314e-03, -6.399949e-04, 7.459562e-05, -3.673164e-06, 0.0, 0.0, 0.0, 0.0),
    11: (90.0, -5.284614e-03, 9.063448e-04, -8.697959e-03, 8.25631e-03, -4.027485e-03, 1.164613e-03, -2.000972e-04, 1.878075e-05, -7.361219e-07, 0.0, 0.0, 0.0, 0.0),
    12: (90.0, 1.435709e-02, -5.436657e-03, -7.632162e-03, 8.198549e-03, -3.874466e-03, 1.083422e-03, -1.896445e-04, 2.046739e-05, -1.248338e-06, 3.296074e-08, 0.0, 0.0, 0.0),
    13: (14.49521, 9.819191e-04, 5.26232e-04, -3.857133e-03, 2.448522e-03, -7.575153e-04, 1.338194e-04, -1.351182e-05, 7.293528e-07, -1.78513e-08, 1.366701e-10, 0.0, 0.0, 0.0),
    14: (3.297323, -2.63337e-02, 9.896925e-03, -3.502557e-03, 1.525988e-04, 3.00779e-04, -1.247328e-04, 2.519675e-05, -2.897543e-06, 1.804137e-07, -4.696741e-09, 0.0, 0.0, 0.0),
    15: (0.03161246, -3.21911e-02, 1.190469e-02, -3.776317e-03, 6.037465e-04, -2.585513e-05, -8.731573e-06, 1.878601e-06, -1.683046e-07, 7.387424e-09, -1.296503e-10, 0.0, 0.0, 0.0),
    16: (-9.168107, -4.294953e-03, -6.169224e-03, 2.504853e-03, -5.831964e-04, 8.061262e-05, -1.069048e-05, 1.832939e-06, -2.381107e-07, 1.767845e-08, -6.749478e-10, 1.035828e-11, 0.0, 0.0),
    17: (-15.77595, 8.504585e-03, -1.457308e-02, 5.667982e-03, -1.285806e-03, 1.812241e-04, -1.618421e-05, 9.103375e-07, -3.070685e-08, 5.29833e-10, -1.863166e-12, -4.662465e-14, 0.0, 0.0),
    19: (-1.091057, -2.005648e-02, -6.931694e-03, 3.901866e-03, -8.849739e-04, 1.181624e-04, -1.027708e-05, 6.076533e-07, -2.473558e-08, 6.846787e-10, -1.233614e-11, 1.306682e-13, -6.180207e-16, 0.0),
    20: (0.1900418, -1.926869e-02, -1.97677e-03, 2.105198e-03, -5.496038e-04, 8.285412e-05, -8.42115e-06, 6.099194e-07, -3.19453e-08, 1.199359e-09, -3.137862e-11, 5.416486e-13, -5.531103e-15, 2.525889e-17),
    21: (7.935951, -2.963971e-02, 3.771952e-03, 2.365108e-04, -1.243374e-04, 1.71691e-05, -1.348185e-06, 6.829e-08, -2.316834e-09, 5.261598e-11, -7.730096e-13, 6.738707e-15, -2.803915e-17, 2.079737e-20),
    22: (-1.060398, -3.034648e-02, 5.80117e-03, -8.602748e-04, 9.593877e-05, -8.245817e-06, 5.51084e-07, -2.827459e-08, 1.085601e-09, -3.021581e-11, 5.859832e-13, -7.463337e-15, 5.592256e-17, -1.864838e-19),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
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
