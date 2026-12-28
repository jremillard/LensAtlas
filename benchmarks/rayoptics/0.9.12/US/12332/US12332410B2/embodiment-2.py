"""US12332410B2/embodiment-2: miniature camera lens, 10 elements, 8.48 mm, f/2. RayOptics 0.9.12.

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
EPD = 8.48 / 2
HALF_FIELD = 42.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.7901, None),  # 1: stop
    (3.078, 1.0324, (1.541, 47.2)),
    (14.236, 0.05, None),
    (15.103, 0.3, (1.686, 18.4)),
    (6.496, 0.357, None),  # 5
    (9.767, 0.3997, (1.686, 18.4)),
    (9.065, 0.2165, None),
    (71.814, 0.5515, (1.544, 56)),
    (-9.947, 0.0623, None),
    (-10.7, 0.3593, (1.566, 37.4)),  # 10
    (-17.373, 0.7958, None),
    (8.841, 0.4965, (1.66, 20.4)),
    (8.328, 0.5676, None),
    (-5.592, 0.5575, (1.544, 56)),
    (-5.962, 0.1388, None),  # 15
    (6.51, 0.5561, (1.587, 28.3)),
    (6.387, 0.1746, None),
    (6.278, 0.7065, (1.544, 56)),
    (9.958, 0.4023, None),
    (-121.422, 0.8567, (1.534, 56)),  # 20
    (4.746, 0.079, None),
    (0.0, 0.521, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.7153, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.6495982, 1.657652e-03, 2.177497e-03, -1.495172e-03, 6.380218e-04, -1.574042e-04, 2.099337e-05, -1.318164e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-48.75142, 1.243748e-03, 2.537011e-03, -2.388039e-03, 1.091525e-03, -2.869151e-04, 3.967141e-05, -2.320946e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-26.31931, 2.459795e-03, 4.593501e-03, -3.808204e-03, 1.851167e-03, -5.053642e-04, 7.509559e-05, -4.599842e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1.987561, 4.721905e-04, 2.104963e-03, -1.322888e-03, 5.364392e-04, -9.719264e-05, 6.436697e-06, 7.727564e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (3.374534, -1.517264e-02, 1.346019e-03, -1.260058e-03, 6.40784e-04, -1.03487e-04, 6.253076e-06, 2.19336e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-7.497279, -9.906605e-03, -1.529634e-04, 6.99226e-04, -6.940654e-04, 4.229065e-04, -9.964307e-05, 9.055838e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (90.0, -6.148766e-03, 1.104831e-02, -1.51291e-02, 1.180351e-02, -5.732759e-03, 1.6797e-03, -2.723191e-04, 1.883231e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (3.682695, -9.357325e-04, -4.660839e-04, 8.198232e-03, -1.200504e-02, 7.865152e-03, -2.858789e-03, 5.984304e-04, -6.779275e-05, 3.214598e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-54.38946, -1.706156e-02, 1.911162e-02, -1.694885e-02, 7.814703e-03, -2.079364e-03, 3.333084e-04, -2.952751e-05, 1.022264e-06, 5.659956e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-56.71964, -9.953578e-03, 1.990977e-03, 4.029107e-04, -2.010164e-03, 1.38704e-03, -4.758008e-04, 9.186558e-05, -9.530016e-06, 4.170484e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (1.75156, -2.700543e-02, 1.867516e-02, -2.432056e-02, 2.072129e-02, -1.16709e-02, 4.383946e-03, -1.104937e-03, 1.842134e-04, -1.94634e-05, 1.179589e-06, -3.122347e-08, 0.0, 0.0, 0.0),
    13: (-0.8060937, -1.482487e-02, -3.116058e-03, 2.937014e-03, -1.492322e-03, 4.426116e-04, -7.980714e-05, 8.618759e-06, -5.177554e-07, 1.441038e-08, -9.656374e-11, 0.0, 0.0, 0.0, 0.0),
    14: (-0.01542269, 2.654391e-02, -2.019062e-02, 9.616527e-03, -3.639858e-03, 9.839325e-04, -1.741045e-04, 1.954111e-05, -1.341245e-06, 5.13217e-08, -8.366109e-10, 0.0, 0.0, 0.0, 0.0),
    15: (-0.3119625, 6.210321e-03, -4.353536e-03, 2.591747e-04, 2.4239e-04, -7.068872e-05, 9.832135e-06, -8.226379e-07, 4.213505e-08, -1.212862e-09, 1.495131e-11, 0.0, 0.0, 0.0, 0.0),
    16: (-12.62773, -2.123221e-02, 7.101981e-03, -3.63773e-03, 1.334374e-03, -3.377192e-04, 5.640585e-05, -6.134666e-06, 4.296087e-07, -1.867992e-08, 4.589303e-10, -4.870828e-12, 0.0, 0.0, 0.0),
    17: (-14.3762, -1.454087e-02, -2.25798e-03, 1.578189e-03, -3.241406e-04, 1.928943e-05, 3.239681e-06, -7.276007e-07, 6.367542e-08, -2.987781e-09, 7.414789e-11, -7.668794e-13, 0.0, 0.0, 0.0),
    18: (-1.138786, -1.756988e-02, -4.736714e-03, 1.905119e-03, -2.816723e-04, 1.854093e-05, 3.206065e-08, -9.806043e-08, 7.757773e-09, -3.107042e-10, 7.089472e-12, -8.730355e-14, 4.478799e-16, 0.0, 0.0),
    19: (0.5358819, -1.942023e-02, 1.262437e-03, -1.496563e-04, 1.024652e-04, -2.486022e-05, 3.006725e-06, -2.112661e-07, 8.891436e-09, -2.05206e-10, 1.28798e-12, 5.468951e-14, -1.379253e-15, 1.01618e-17, 0.0),
    20: (-1.0, -3.936377e-02, 7.140468e-03, -2.459385e-04, -9.859393e-05, 1.900939e-05, -1.802483e-06, 1.096587e-07, -4.616558e-09, 1.380602e-10, -2.935639e-12, 4.347437e-14, -4.266821e-16, 2.495973e-18, -6.591084e-21),
    21: (-1.074046, -3.270702e-02, 6.74192e-03, -9.84935e-04, 1.042756e-04, -8.358898e-06, 5.175413e-07, -2.463617e-08, 8.824831e-10, -2.30691e-11, 4.229658e-13, -5.124868e-15, 3.674733e-17, -1.179436e-19, 3.168185e-25),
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
    9: 18,
    10: 20,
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
