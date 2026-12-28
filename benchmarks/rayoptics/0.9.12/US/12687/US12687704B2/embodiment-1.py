"""US12687704B2/embodiment-1: miniature camera lens, 7 elements, 8.074 mm, f/1.75. RayOptics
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
EPD = 8.074 / 1.75
HALF_FIELD = 43.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.069, None),  # 1: stop
    (3.468, 1.317, (1.4959, 81.65)),
    (12.094, 0.3, None),
    (11.257, 0.275, (1.67, 19.39)),
    (9.433, 0.884, None),  # 5
    (-71.151, 0.348, (1.67, 19.39)),
    (37.241, 0.062, None),
    (144.113, 0.814, (1.5444, 55.82)),
    (433.333, 0.608, None),
    (7.086, 0.556, (1.5661, 37.71)),  # 10
    (6.677, 0.399, None),
    (4.264, 0.69, (1.5444, 55.82)),
    (-58.365, 1.194, None),
    (7.9, 0.525, (1.5346, 55.69)),
    (2.357, 0.368, None),  # 15
    (0.0, 0.31, (1.5168, 64.17)),
    (0.0, 1.212, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.049545, -1.3182e-03, 3.7026e-03, -4.5874e-03, 3.0093e-03, -1.1704e-03, 2.7747e-04, -3.9478e-05, 3.0967e-06, -1.0309e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.10633, -1.9663e-03, -2.4895e-03, 3.6361e-03, -2.9583e-03, 1.4098e-03, -4.043e-04, 6.8935e-05, -6.453e-06, 2.5518e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.0177, -6.4295e-03, 2.1052e-03, -1.816e-03, 1.6942e-03, -8.3437e-04, 2.506e-04, -4.4728e-05, 4.3958e-06, -1.8469e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.23375, -4.0553e-03, 2.7812e-03, -3.7202e-03, 3.9092e-03, -2.2977e-03, 8.3068e-04, -1.8014e-04, 2.1514e-05, -1.0761e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (766.68, -6.7906e-03, -4.7211e-03, 2.076e-03, -1.453e-03, 7.0207e-04, -2.1495e-04, 3.965e-05, -3.8598e-06, 1.5312e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.3214, 4.6192e-03, -1.3268e-02, 6.56e-03, -2.472e-03, 6.8013e-04, -1.2797e-04, 1.4215e-05, -6.4052e-07, -4.6348e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (164.7, 2.3351e-03, -8.6473e-03, 2.533e-03, 3.9727e-04, -4.576e-04, 1.3603e-04, -2.1448e-05, 1.8488e-06, -6.8158e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-724.99, -1.3819e-02, 1.9798e-03, -1.7447e-03, 9.027e-04, -2.7243e-04, 5.1648e-05, -5.9505e-06, 3.605e-07, -7.9281e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-3.1928, -1.8088e-02, 1.4221e-03, 3.0298e-03, -2.2591e-03, 7.3356e-04, -7.952e-05, -3.0151e-05, 1.5568e-05, -3.522e-06, 4.8629e-07, -4.3206e-08, 2.416e-09, -7.7445e-11, 1.0846e-12),
    11: (-0.83764, -1.9371e-02, -1.6152e-02, 1.5109e-02, -7.3072e-03, 2.42e-03, -5.8265e-04, 1.0333e-04, -1.3514e-05, 1.2972e-06, -9.0101e-08, 4.4007e-09, -1.4314e-10, 2.7806e-12, -2.4377e-14),
    12: (-1.1795, 3.0739e-02, -2.2872e-02, 9.6634e-03, -3.361e-03, 8.6953e-04, -1.6116e-04, 2.1309e-05, -2.0235e-06, 1.3871e-07, -6.8321e-09, 2.3679e-10, -5.5e-12, 7.7044e-14, -4.9281e-16),
    13: (93.045, 4.605e-02, -7.0211e-03, -2.1891e-03, 1.1686e-03, -2.647e-04, 3.7888e-05, -3.7841e-06, 2.7507e-07, -1.4789e-08, 5.8548e-10, -1.6627e-11, 3.2028e-13, -3.7386e-15, 1.9903e-17),
    14: (-0.82284, -4.8859e-02, 7.7153e-03, -1.1389e-03, 1.4717e-04, -1.2012e-05, 4.6461e-07, 7.5632e-09, -1.916e-09, 1.1039e-10, -3.6033e-12, 7.3591e-14, -9.283e-16, 6.5708e-18, -1.9643e-20),
    15: (-1.0187, -6.4053e-02, 1.4622e-02, -2.9549e-03, 4.6757e-04, -5.5095e-05, 4.7645e-06, -3.0153e-07, 1.3944e-08, -4.6848e-10, 1.1276e-11, -1.8904e-13, 2.0927e-15, -1.3728e-17, 4.0358e-20),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
