"""US11867880B2/example-2: miniature camera lens, 7 elements, 6.2 mm, f/1.86. RayOptics 0.9.12.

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
EPD = 6.2 / 1.86
HALF_FIELD = 43.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.7202, None),  # 1: stop
    (2.2644, 0.9974, (1.55, 56.1)),
    (7.919, 0.1029, None),
    (16.6771, 0.3, (1.68, 19.2)),
    (6.8115, 0.3366, None),  # 5
    (31.8409, 0.3, (1.68, 19.2)),
    (30.9217, 0.1666, None),
    (36.7407, 0.4118, (1.55, 56.1)),
    (51.95, 0.5017, None),
    (16.521, 0.51, (1.57, 37.3)),  # 10
    (23.6966, 0.5463, None),
    (4.1831, 0.6194, (1.55, 56.1)),
    (24.4914, 0.9604, None),
    (-2.4263, 0.55, (1.54, 55.7)),
    (25.0455, 0.1827, None),  # 15
    (0.0, 0.21, (1.51, 64.2)),
    (0.0, 0.3842, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0713, 8.2006e-04, -2.0738e-05, 1.9672e-03, -4.253e-03, 4.8377e-03, -3.2568e-03, 1.275e-03, -2.7125e-04, 2.3701e-05),
    3: (-40.2214, -1.5644e-02, 1.0582e-02, -7.0086e-03, 6.2476e-03, -4.3483e-03, 1.4499e-03, -1.0619e-04, -5.3389e-05, 1.0053e-05),
    4: (6.7515, -2.4857e-02, 1.2683e-02, 3.6654e-02, -7.5837e-02, 7.8766e-02, -4.9779e-02, 1.9118e-02, -4.0755e-03, 3.7102e-04),
    5: (4.1265, -9.0544e-03, 3.3768e-02, -4.4317e-02, 7.3611e-02, -8.7428e-02, 6.4838e-02, -2.8717e-02, 7.0237e-03, -7.2852e-04),
    6: (91.8371, -2.8057e-02, 3.1932e-02, -8.3535e-02, 1.5035e-01, -1.8166e-01, 1.407e-01, -6.7115e-02, 1.8006e-02, -2.0856e-03),
    7: (83.6107, -2.9457e-02, 2.1365e-02, -1.117e-02, -1.619e-02, 3.7709e-02, -3.3681e-02, 1.5974e-02, -3.8753e-03, 3.7877e-04),
    8: (57.7377, -4.1723e-02, 1.1249e-02, 3.9976e-03, -1.7412e-02, 1.2957e-02, -1.9333e-03, -2.3809e-03, 1.2881e-03, -1.8904e-04),
    9: (-22.8091, -4.154e-02, 2.0595e-02, -2.9013e-02, 2.8862e-02, -2.0619e-02, 9.2395e-03, -2.3962e-03, 3.0193e-04, -9.9421e-06),
    10: (12.6813, -4.4464e-02, 1.8688e-02, -2.622e-02, 2.9995e-02, -2.3015e-02, 1.0685e-02, -2.9237e-03, 4.3153e-04, -2.621e-05),
    11: (18.1611, -5.2786e-02, 1.1465e-02, -4.0799e-03, 2.6787e-03, -1.5117e-03, 4.91e-04, -8.5227e-05, 7.4507e-06, -2.5915e-07),
    12: (0.0, -1.7424e-02, -9.8455e-03, 2.2951e-03, -2.8369e-04, 3.7258e-05, -4.4971e-06, 3.3894e-07, -1.3407e-08, 2.1464e-10),
    13: (18.5482, 2.2559e-02, -1.8026e-02, 3.8497e-03, -3.5599e-04, 3.9063e-06, 2.265e-06, -2.166e-07, 8.4984e-09, -1.2712e-10),
    14: (-4.0471, -1.7698e-02, -5.5431e-04, 1.4313e-03, -2.9108e-04, 2.964e-05, -1.7819e-06, 6.4324e-08, -1.295e-09, 1.1206e-11),
    15: (22.8276, -1.5074e-02, 2.8283e-04, 5.271e-04, -1.2183e-04, 1.3088e-05, -8.0006e-07, 2.8736e-08, -5.6727e-10, 4.7558e-12),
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
