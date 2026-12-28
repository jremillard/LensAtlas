"""US12332410B2/embodiment-4: miniature camera lens, 10 elements, 8.49 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 8.49 / 2.2
HALF_FIELD = 41.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.208, 1.1383, (1.545, 56.1)),  # 1
    (16.117, 0.1889, None),
    (0.0, 0.05, None),  # 3: stop
    (16.1, 0.31, (1.686, 18.4)),
    (6.938, 0.3064, None),  # 5
    (10.871, 0.31, (1.634, 23.8)),
    (14.58, 0.2601, None),
    (-35.279, 0.6488, (1.544, 56)),
    (-8.835, 0.0502, None),
    (-8.947, 0.332, (1.66, 20.4)),  # 10
    (-13.686, 0.7661, None),
    (8.012, 0.4297, (1.639, 23.5)),
    (7.953, 0.5542, None),
    (-5.432, 0.5862, (1.544, 56)),
    (-5.388, 0.0503, None),  # 15
    (7.601, 0.5544, (1.587, 28.3)),
    (6.456, 0.0937, None),
    (6.417, 0.6915, (1.544, 56)),
    (10.875, 0.5697, None),
    (-23.585, 0.6915, (1.534, 56)),  # 20
    (5.383, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.5049, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-0.6779721, 2.623958e-03, 2.759199e-04, -6.264313e-05, 2.878554e-05, -9.020403e-06, 1.584844e-06, -1.881718e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-58.78066, 5.793235e-04, 2.447136e-03, -1.746472e-03, 5.507025e-04, -9.584291e-05, 8.116488e-06, -2.728168e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-28.96894, 2.294447e-03, 2.764007e-03, -1.26341e-03, 2.533876e-04, 6.700934e-06, -7.349656e-06, 7.295333e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (2.213595, 9.572303e-04, -7.942734e-05, 1.221167e-03, -8.543323e-04, 3.055232e-04, -4.935765e-05, 3.401619e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (3.581431, -1.430721e-02, -1.690843e-04, -4.290486e-05, -2.6892e-05, 1.0554e-04, -2.442422e-05, 1.23936e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-10.79895, -9.296561e-03, -1.136942e-03, 8.047344e-04, -3.38072e-04, 1.779022e-04, -2.715116e-05, 5.802324e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-11.46821, 7.842506e-04, -5.742158e-03, 5.815002e-03, -4.30509e-03, 1.934274e-03, -5.142524e-04, 7.695818e-05, -5.032493e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (1.971096, 8.28954e-03, -8.423147e-03, 2.188869e-03, 1.35129e-03, -1.61574e-03, 7.148568e-04, -1.675058e-04, 2.090862e-05, -1.122536e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-46.89336, -1.005331e-02, 1.014939e-02, -2.062165e-02, 1.881739e-02, -9.573397e-03, 2.914266e-03, -5.264598e-04, 5.222205e-05, -2.203701e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-50.2841, -1.009181e-02, 5.234507e-03, -9.990927e-03, 8.722866e-03, -4.245864e-03, 1.23846e-03, -2.160311e-04, 2.083901e-05, -8.52975e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.5389896, -1.59857e-02, -4.94714e-03, 7.045137e-03, -5.50859e-03, 2.606395e-03, -7.868292e-04, 1.503101e-04, -1.755833e-05, 1.140244e-06, -3.131849e-08, 3.856e-12, 0.0, 0.0, 0.0),
    13: (0.2588246, -1.920918e-02, 3.592847e-03, -2.389764e-03, 8.561355e-04, -1.765464e-04, 1.916002e-05, -6.964539e-07, -4.714053e-08, 4.856405e-09, -1.154689e-10, 0.0, 0.0, 0.0, 0.0),
    14: (-0.3942436, 1.56915e-02, -7.64784e-03, 2.081588e-03, -1.056053e-03, 4.38145e-04, -1.003562e-04, 1.317832e-05, -1.006185e-06, 4.176077e-08, -7.298754e-10, 0.0, 0.0, 0.0, 0.0),
    15: (-0.5279704, -1.714119e-03, 6.152332e-03, -5.076178e-03, 1.677957e-03, -2.989513e-04, 3.195549e-05, -2.100414e-06, 8.19996e-08, -1.69571e-09, 1.345387e-11, 0.0, 0.0, 0.0, 0.0),
    16: (-12.85195, -2.676496e-02, 1.141719e-02, -5.020691e-03, 1.53918e-03, -3.512279e-04, 5.659897e-05, -6.131926e-06, 4.323981e-07, -1.896209e-08, 4.688855e-10, -4.991418e-12, 0.0, 0.0, 0.0),
    17: (-15.23915, -1.437002e-02, -3.175083e-03, 2.670253e-03, -8.008646e-04, 1.328824e-04, -1.351282e-05, 8.706584e-07, -3.52185e-08, 8.440314e-10, -1.030657e-11, 4.078611e-14, 0.0, 0.0, 0.0),
    18: (-1.149818, -1.695169e-02, -5.585078e-03, 2.330344e-03, -3.821879e-04, 3.249732e-05, -1.229562e-06, -2.045495e-08, 4.490079e-09, -2.190726e-10, 5.492553e-12, -7.239406e-14, 3.975615e-16, 0.0, 0.0),
    19: (0.7496358, -1.802704e-02, 9.511436e-04, -1.601036e-04, 1.224856e-04, -3.018351e-05, 3.822325e-06, -2.942774e-07, 1.470048e-08, -4.847056e-10, 1.034208e-11, -1.335557e-13, 8.871275e-16, -1.847599e-18, 0.0),
    20: (-1.40465, -4.113995e-02, 8.23103e-03, -6.356859e-04, -8.114019e-06, 5.521329e-06, -4.639675e-07, 1.804095e-08, -1.882029e-10, -1.464776e-11, 8.066e-13, -2.030647e-14, 2.932003e-16, -2.3484e-18, 8.142848e-21),
    21: (-1.071783, -3.230136e-02, 6.246983e-03, -7.832056e-04, 6.215481e-05, -2.971735e-06, 6.229941e-08, 1.695028e-09, -1.756386e-10, 6.443397e-12, -1.374812e-13, 1.788553e-15, -1.320566e-17, 4.250941e-20, 4.164299e-25),
}  # fmt: skip

ELEMENTS = {
    1: 1,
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
