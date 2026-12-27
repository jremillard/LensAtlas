"""US11693218B2/embodiment-2: miniature camera lens, 8 elements, 5.963 mm, f/2.48. RayOptics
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
EPD = 5.963 / 2.48
HALF_FIELD = 24.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.456, None),  # 1: stop
    (1.746, 0.708, (1.5444, 55.82)),
    (-12.256, 0.03, None),
    (-11.856, 0.252, (1.67, 19.39)),
    (863.826, 0.05, None),  # 5
    (12.175, 0.23, (1.6153, 25.94)),
    (4.431, 0.03, None),
    (4.225, 0.23, (1.67, 19.39)),
    (2.488, 0.364, None),
    (-2.936, 0.23, (1.5444, 55.82)),  # 10
    (-4.872, 0.03, None),
    (2.81, 0.422, (1.67, 19.39)),
    (7.338, 1.073, None),
    (-4.305, 0.803, (1.67, 19.39)),
    (-46.566, 0.278, None),  # 15
    (-3.88, 0.404, (1.5444, 55.82)),
    (-4.619, 0.2, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.037519, 1.5876e-03, 1.0237e-04, 4.3631e-03, -1.0079e-02, 1.5861e-02, -1.7519e-02, 1.2771e-02, -5.6549e-03, 1.1019e-03),
    3: (49.589, 4.7267e-02, -1.5156e-01, 4.4845e-01, -7.8388e-01, 8.8232e-01, -6.6938e-01, 3.3809e-01, -1.0298e-01, 1.4136e-02),
    4: (-58.3, 5.3821e-02, -2.1226e-01, 5.8984e-01, -1.003e+00, 1.1354e+00, -8.9057e-01, 4.7722e-01, -1.5743e-01, 2.3579e-02),
    5: (200.0, 5.7438e-02, -1.8986e-01, 2.6449e-01, 2.0713e-01, -1.1876e+00, 1.7203e+00, -1.2483e+00, 4.5945e-01, -6.746e-02),
    6: (-199.93, -1.6385e-03, 3.2117e-02, -5.6805e-01, 2.3349e+00, -4.8346e+00, 5.7892e+00, -4.0674e+00, 1.5652e+00, -2.5368e-01),
    7: (-124.77, 1.8271e-02, 2.7471e-01, -2.3716e+00, 7.3932e+00, -1.2055e+01, 1.0659e+01, -4.5049e+00, 3.3922e-01, 2.4097e-01),
    8: (-84.369, 2.6643e-03, 2.8376e-01, -2.3215e+00, 7.4536e+00, -1.2207e+01, 1.0743e+01, -4.5584e+00, 3.7673e-01, 2.3189e-01),
    9: (-2.5305, -1.8958e-02, 7.8613e-03, -1.8415e-01, 1.044e+00, -1.71e+00, 1.2814e+00, -3.2889e-01, -1.2009e-01, 5.1258e-02),
    10: (5.5502, 1.8299e-01, -3.6358e-01, 4.3569e-01, -4.1217e-01, 4.6165e-01, 7.072e-03, -1.1719e+00, 1.524e+00, -6.4756e-01),
    11: (-7.6725, 1.2738e-01, -1.5785e-01, 3.4137e-02, -2.786e-03, 6.0355e-01, -1.7263e+00, 2.0287e+00, -1.1561e+00, 2.6655e-01),
    12: (-3.2388, -4.9714e-02, 1.8252e-01, -3.1356e-01, 5.4854e-01, -6.9565e-01, 5.8405e-01, -3.0801e-01, 9.2969e-02, -1.2253e-02),
    13: (-9.1818, -6.0488e-02, 1.1983e-01, -9.867e-02, 1.274e-01, -1.2551e-01, 1.227e-01, -9.5415e-02, 4.3772e-02, -8.2913e-03),
    14: (4.2691, -8.103e-02, 1.0361e-03, -1.304e-03, 3.7867e-02, -9.3711e-02, 1.0623e-01, -6.4173e-02, 2.0271e-02, -2.6026e-03),
    15: (103.96, -6.5457e-03, -9.559e-02, 1.3289e-01, -9.6764e-02, 4.3216e-02, -1.2182e-02, 2.1156e-03, -2.0684e-04, 8.7198e-06),
    16: (-4.1553, 1.2371e-01, -3.195e-01, 3.4078e-01, -2.0681e-01, 7.6695e-02, -1.7472e-02, 2.3137e-03, -1.5206e-04, 3.0714e-06),
    17: (-54.782, 3.383e-02, -1.5291e-01, 1.509e-01, -8.6608e-02, 3.2355e-02, -8.1702e-03, 1.371e-03, -1.4015e-04, 6.6667e-06),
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
