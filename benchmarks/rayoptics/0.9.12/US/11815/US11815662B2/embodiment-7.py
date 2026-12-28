"""US11815662B2/embodiment-7: miniature camera lens, 9 elements, 6.69 mm, f/1.69. RayOptics 0.9.12.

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
EPD = 6.69 / 1.69
HALF_FIELD = 42.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.66, None),  # 1: stop
    (3.24, 0.98, (1.545, 56.1)),
    (14.02, 0.132, None),
    (6.162, 0.35, (1.72, 16)),
    (4.526, 0.561, None),  # 5
    (13.364, 0.3, (1.7, 17.5)),
    (13.274, 0.25, None),
    (-7477.929, 0.764, (1.544, 56)),
    (-7.721, 0.12, None),
    (-5.921, 0.518, (1.544, 56)),  # 10
    (-4.527, 0.063, None),
    (-4.734, 0.45, (1.639, 23.5)),
    (-20.62, 0.088, None),
    (3.696, 0.48, (1.639, 23.5)),
    (3.188, -0.271, None),  # 15
    (0.0, 0.546, None),
    (3.218, 0.711, (1.566, 37.4)),
    (-1060.178, 1.068, None),
    (-6.626, 0.637, (1.566, 37.4)),
    (4.371, 0.5, None),  # 20
    (0.0, 0.26, (1.517, 64.2)),
    (0.0, 0.244, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.38771, 1.1913e-03, 1.7543e-03, -1.8342e-03, 1.1348e-03, -3.7492e-04, 6.215e-05, -4.0332e-06, 0.0, 0.0),
    3: (-34.007, -1.2328e-02, 1.1277e-02, -6.0103e-03, 2.2958e-03, -6.0959e-04, 9.6901e-05, -6.3829e-06, 0.0, 0.0),
    4: (0.94234, -2.5141e-02, 1.6653e-02, -7.7634e-03, 2.7068e-03, -6.6627e-04, 1.0271e-04, -6.3229e-06, 0.0, 0.0),
    5: (0.7217, -1.8082e-02, 8.6767e-03, -3.0178e-03, 5.7545e-04, -8.1327e-05, 8.8435e-06, -8.8719e-07, 0.0, 0.0),
    6: (22.689, -2.423e-02, -3.5006e-03, 3.1241e-03, -1.6659e-03, 3.8605e-04, -3.8185e-05, 0.0, 0.0, 0.0),
    7: (9.3542, -2.1339e-02, -4.6767e-03, 3.2017e-03, -1.0055e-03, 2.0878e-04, -1.4684e-05, 0.0, 0.0, 0.0),
    8: (90.0, -7.489e-03, -4.9433e-03, 1.3456e-03, -2.6417e-04, 1.2702e-04, -2.5647e-05, 1.645e-06, 1.28e-09, 5.0572e-10),
    9: (6.8223, -4.183e-03, -8.7935e-04, -1.0537e-05, 6.6432e-06, 1.1131e-06, 1.2375e-07, 0.0, 0.0, 0.0),
    10: (2.4732, -1.9834e-04, -2.8625e-03, 2.3764e-03, -1.1207e-03, 2.7819e-04, -3.5207e-05, 1.7964e-06, 0.0, 0.0),
    11: (-2.8674, -1.1675e-02, 8.8261e-04, -6.6012e-04, -3.0613e-04, 2.257e-04, -3.9632e-05, 1.9212e-06, 6.5859e-08, -2.1351e-09),
    12: (-24.596, -2.0345e-02, 1.4339e-03, 3.5796e-03, -3.218e-03, 1.2386e-03, -2.4851e-04, 2.7442e-05, -1.5888e-06, 3.7648e-08),
    13: (-14.314, -2.956e-03, -4.2541e-03, 1.1621e-03, 5.2753e-05, -1.0322e-04, 2.5478e-05, -2.7917e-06, 1.4103e-07, -2.5834e-09),
    14: (0.073386, -3.9838e-02, 2.4676e-02, -1.284e-02, 4.0172e-03, -8.244e-04, 1.131e-04, -1.0187e-05, 5.4509e-07, -1.2932e-08),
    15: (-1.2746, -6.5478e-02, 3.6805e-02, -1.447e-02, 3.4905e-03, -5.3397e-04, 5.1799e-05, -3.0752e-06, 1.0177e-07, -1.4383e-09),
    17: (-0.60772, -2.2451e-02, 2.2232e-03, -7.7711e-04, 4.458e-05, 1.3527e-05, -2.384e-06, 1.6347e-07, -5.3709e-09, 7.0338e-11),
    18: (20.0, 3.67e-02, -1.3733e-02, 2.3357e-03, -2.4922e-04, 1.7461e-05, -7.559e-07, 1.6705e-08, -6.209e-11, -2.6764e-12),
    19: (-34.977, -2.5439e-02, 1.7782e-03, 1.1237e-04, -9.7624e-06, -1.0842e-06, 1.6116e-07, -8.1437e-09, 1.9237e-10, -1.7951e-12),
    20: (-0.81167, -2.6744e-02, 3.1141e-03, -2.5256e-04, 1.1207e-05, -1.3922e-07, -9.0053e-09, 4.1682e-10, -6.1673e-12, 2.3153e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 17, 9: 19}  # number: front surface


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
