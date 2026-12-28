"""US12736780B2/embodiment-4: miniature camera lens, 7 elements, 8.614 mm, f/1.75. RayOptics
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
EPD = 8.614 / 1.75
HALF_FIELD = 41.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.475, None),  # 1: stop
    (3.391, 1.7, (1.4959, 81.65)),
    (9.728, 0.25, None),
    (11.835, 0.542, (1.67, 19.39)),
    (10.107, 0.652, None),  # 5
    (-101.211, 0.236, (1.67, 19.39)),
    (37.759, 0.032, None),
    (27.558, 0.655, (1.5444, 55.82)),
    (-327.97, 0.796, None),
    (11.513, 0.719, (1.5661, 37.71)),  # 10
    (6.948, 0.151, None),
    (5.089, 0.635, (1.5444, 55.82)),
    (-44.141, 1.044, None),
    (10.977, 1.018, (1.5346, 55.69)),
    (2.498, 0.35, None),  # 15
    (0.0, 0.31, (1.5168, 64.17)),
    (0.0, 1.067, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.0055176, -1.3172e-03, 3.6984e-03, -4.5795e-03, 3.012e-03, -1.1706e-03, 2.7749e-04, -3.9472e-05, 3.0978e-06, -1.0326e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-2.4524, -2.9229e-03, -2.3126e-03, 3.6421e-03, -2.9625e-03, 1.4106e-03, -4.0406e-04, 6.8901e-05, -6.4542e-06, 2.5507e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.9963, -6.3262e-03, 1.8119e-03, -1.8607e-03, 1.6906e-03, -8.3541e-04, 2.5047e-04, -4.48e-05, 4.4024e-06, -1.8401e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (2.8445, -3.958e-03, 2.7081e-03, -3.7895e-03, 3.8897e-03, -2.2978e-03, 8.31e-04, -1.8009e-04, 2.1489e-05, -1.0833e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (1120.6, -5.8354e-03, -4.8127e-03, 2.0598e-03, -1.4521e-03, 7.0318e-04, -2.1544e-04, 3.9838e-05, -3.8853e-06, 1.4858e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-28.139, 4.0511e-03, -1.3377e-02, 6.5512e-03, -2.4513e-03, 6.8031e-04, -1.2825e-04, 1.4107e-05, -6.4391e-07, -1.7555e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-71.187, 1.0122e-03, -8.6344e-03, 2.5673e-03, 4.0582e-04, -4.5815e-04, 1.3571e-04, -2.1446e-05, 1.8356e-06, -6.6655e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (4986.3, -1.1565e-02, 1.9097e-03, -1.7585e-03, 9.0253e-04, -2.7224e-04, 5.1649e-05, -5.951e-06, 3.5821e-07, -7.6683e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (2.9665, -1.5207e-02, 1.1182e-03, 3.0235e-03, -2.2592e-03, 7.334e-04, -7.948e-05, -3.015e-05, 1.5568e-05, -3.522e-06, 4.8629e-07, -4.3206e-08, 2.416e-09, -7.7446e-11, 1.0846e-12),
    11: (-1.7031, -1.973e-02, -1.6147e-02, 1.511e-02, -7.3072e-03, 2.42e-03, -5.8265e-04, 1.0333e-04, -1.3514e-05, 1.2972e-06, -9.0101e-08, 4.4007e-09, -1.4314e-10, 2.7806e-12, -2.4377e-14),
    12: (-0.93703, 3.0955e-02, -2.2888e-02, 9.6636e-03, -3.3611e-03, 8.6953e-04, -1.6116e-04, 2.1309e-05, -2.0235e-06, 1.3871e-07, -6.8321e-09, 2.3679e-10, -5.5e-12, 7.7044e-14, -4.9281e-16),
    13: (57.424, 4.5096e-02, -6.9924e-03, -2.1893e-03, 1.1685e-03, -2.647e-04, 3.7888e-05, -3.7841e-06, 2.7507e-07, -1.4789e-08, 5.8548e-10, -1.6627e-11, 3.2028e-13, -3.7386e-15, 1.9901e-17),
    14: (-0.80726, -4.8855e-02, 7.7149e-03, -1.139e-03, 1.4717e-04, -1.2012e-05, 4.6461e-07, 7.5632e-09, -1.916e-09, 1.1039e-10, -3.6033e-12, 7.3591e-14, -9.283e-16, 6.5708e-18, -1.9643e-20),
    15: (-0.99056, -6.3965e-02, 1.4619e-02, -2.9549e-03, 4.6757e-04, -5.5096e-05, 4.7645e-06, -3.0153e-07, 1.3944e-08, -4.6848e-10, 1.1276e-11, -1.8904e-13, 2.0927e-15, -1.3728e-17, 4.0358e-20),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
