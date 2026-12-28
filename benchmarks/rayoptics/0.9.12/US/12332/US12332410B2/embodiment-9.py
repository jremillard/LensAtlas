"""US12332410B2/embodiment-9: miniature camera lens, 10 elements, 8.59 mm, f/2. RayOptics 0.9.12.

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
EPD = 8.59 / 2
HALF_FIELD = 42.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.8241, None),  # 1: stop
    (3.106, 1.0573, (1.545, 56.1)),
    (13.52, 0.05, None),
    (14.343, 0.3, (1.686, 18.4)),
    (6.721, 0.3885, None),  # 5
    (9.723, 0.3762, (1.686, 18.4)),
    (9.561, 0.1804, None),
    (0.0, 0.0797, None),
    (150.215, 0.6069, (1.544, 56)),
    (-10.125, 0.05, None),  # 10
    (-10.726, 0.344, (1.566, 37.4)),
    (-19.819, 0.7509, None),
    (8.102, 0.4649, (1.665, 32.4)),
    (8.128, 0.5823, None),
    (-5.449, 0.5511, (1.544, 56)),  # 15
    (-5.581, 0.0938, None),
    (7.175, 0.5217, (1.587, 28.3)),
    (6.23, 0.1298, None),
    (6.055, 0.6983, (1.544, 56)),
    (9.768, 0.3975, None),  # 20
    (3123.759, 0.7159, (1.534, 56)),
    (4.647, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.7856, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.6503445, 2.584702e-03, 6.616799e-04, -4.197524e-04, 2.071809e-04, -6.023511e-05, 9.212541e-06, -6.755404e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-48.54326, 1.52707e-03, 9.629253e-04, -1.705629e-04, -3.056133e-04, 1.574402e-04, -3.007983e-05, 2.003611e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-25.78915, 2.316874e-03, 2.831153e-03, -8.55505e-04, -8.136461e-05, 1.27562e-04, -2.761689e-05, 1.951482e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (2.031429, -2.026984e-04, 1.93965e-03, -2.835312e-04, -2.54844e-04, 1.807933e-04, -4.019564e-05, 3.622473e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (3.195245, -1.28749e-02, -3.658143e-03, 3.662937e-03, -2.068812e-03, 7.398365e-04, -1.310273e-04, 9.240675e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-7.048151, -8.984303e-03, -1.426526e-03, 1.057355e-03, -4.538162e-04, 2.108024e-04, -3.525493e-05, 1.931801e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (44.20865, -4.948486e-03, 1.016641e-02, -1.470564e-02, 1.097317e-02, -4.91808e-03, 1.309958e-03, -1.895434e-04, 1.141574e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (4.690962, 1.153965e-04, 8.842147e-03, -1.497488e-02, 1.205726e-02, -6.098018e-03, 1.974208e-03, -3.925415e-04, 4.351158e-05, -2.075072e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-55.41954, -1.575551e-02, 2.236735e-02, -2.847934e-02, 2.076914e-02, -9.562177e-03, 2.817244e-03, -5.09988e-04, 5.151269e-05, -2.224593e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-47.54482, -1.09854e-02, 3.701633e-03, -3.141747e-03, 1.777198e-03, -7.739342e-04, 2.431455e-04, -4.957279e-05, 5.773727e-06, -2.84617e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (2.169779, -1.953072e-02, -2.215022e-04, 3.903393e-03, -4.836455e-03, 3.124475e-03, -1.271213e-03, 3.384879e-04, -5.91873e-05, 6.552892e-06, -4.160483e-07, 1.152545e-08, 0.0, 0.0, 0.0),
    14: (0.1922774, -1.879979e-02, 3.428781e-03, -2.152888e-03, 7.13368e-04, -1.334347e-04, 1.199274e-05, -3.551962e-08, -7.759683e-08, 5.247522e-09, -1.050033e-10, 0.0, 0.0, 0.0, 0.0),
    15: (-0.3646707, 1.657658e-02, -8.026974e-03, 2.038808e-03, -1.008932e-03, 4.184337e-04, -9.469853e-05, 1.223615e-05, -9.205269e-07, 3.782021e-08, -6.586361e-10, 0.0, 0.0, 0.0, 0.0),
    16: (-0.4278608, 1.880538e-03, 2.176551e-03, -3.238949e-03, 1.223942e-03, -2.322929e-04, 2.602274e-05, -1.794e-06, 7.416197e-08, -1.655032e-09, 1.476447e-11, 0.0, 0.0, 0.0, 0.0),
    17: (-13.54982, -1.937086e-02, 3.328607e-03, -8.640725e-04, 2.478211e-04, -8.764613e-05, 2.017212e-05, -2.709007e-06, 2.172949e-07, -1.031904e-08, 2.68268e-10, -2.94645e-12, 0.0, 0.0, 0.0),
    18: (-13.83024, -1.223564e-02, -7.106197e-03, 4.966295e-03, -1.514244e-03, 2.686973e-04, -3.024712e-05, 2.230609e-06, -1.07571e-07, 3.267191e-09, -5.66378e-11, 4.263014e-13, 0.0, 0.0, 0.0),
    19: (-1.152302, -1.807218e-02, -5.749678e-03, 2.404832e-03, -3.886196e-04, 3.119208e-05, -8.335114e-07, -6.685453e-08, 7.558087e-09, -3.420902e-10, 8.45616e-12, -1.118234e-13, 6.196969e-16, 0.0, 0.0),
    20: (0.6439482, -1.608758e-02, 3.829822e-04, -3.419334e-04, 2.400726e-04, -5.700539e-05, 7.334922e-06, -5.904475e-07, 3.148362e-08, -1.131224e-09, 2.705199e-11, -4.108505e-13, 3.554428e-15, -1.313128e-17, 0.0),
    21: (12.4933, -4.021534e-02, 7.472806e-03, -3.197972e-04, -8.302337e-05, 1.632838e-05, -1.484256e-06, 8.409843e-08, -3.199145e-09, 8.297181e-11, -1.434255e-12, 1.530371e-14, -7.945076e-17, -3.901496e-20, 1.726478e-21),
    22: (-1.062896, -3.731853e-02, 8.048044e-03, -1.190797e-03, 1.226101e-04, -9.199964e-06, 5.216888e-07, -2.279905e-08, 7.651462e-10, -1.920849e-11, 3.449504e-13, -4.144121e-15, 2.964202e-17, -9.514202e-20, 8.820219e-25),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 9,
    5: 11,
    6: 13,
    7: 15,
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
