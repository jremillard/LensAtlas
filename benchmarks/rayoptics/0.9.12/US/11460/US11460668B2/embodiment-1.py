"""US11460668B2/embodiment-1: miniature camera lens, 6 elements, 4.156 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.156 / 2
HALF_FIELD = 36.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.351, None),  # 1: stop
    (2.078, 0.499, (1.5462, 55.95)),
    (2.737, 0.135, None),
    (2.032, 0.203, (1.6682, 20.4)),
    (1.951, 0.319, None),  # 5
    (12.254, 0.505, (1.5462, 55.95)),
    (12.075, 0.128, None),
    (-5.317, 0.38, (1.6682, 20.4)),
    (-834.259, 0.006, None),
    (10.399, 0.731, (1.5462, 55.95)),  # 10
    (-1.336, 0.878, None),
    (1.477, 0.198, (1.5462, 55.95)),
    (0.796, 0.85, None),
    (0.0, 0.21, (1.5187, 64.17)),
    (0.0, 0.687, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.3195, 7.736e-03, -9.5675e-02, 6.7966e-01, -2.3877e+00, 5.1678e+00, -6.9914e+00, 5.802e+00, -2.7032e+00, 5.4543e-01),
    3: (-12.464, -5.3347e-02, 3.3298e-01, -1.0383e+00, 2.8672e+00, -6.158e+00, 9.2832e+00, -8.9338e+00, 4.8532e+00, -1.1017e+00),
    4: (-12.662, -1.6134e-01, 1.8115e-01, -7.5829e-01, 2.875e+00, -8.6538e+00, 1.6855e+01, -1.9848e+01, 1.2952e+01, -3.5944e+00),
    5: (-15.968, -4.7296e-02, -1.3132e-01, -3.0568e-02, 1.5519e+00, -6.6872e+00, 1.4403e+01, -1.7219e+01, 1.102e+01, -2.9316e+00),
    6: (-210.0, -1.9981e-01, 2.6866e-02, 1.622e-02, -8.0195e-01, 2.734e+00, -5.509e+00, 6.5238e+00, -4.1598e+00, 1.0819e+00),
    7: (-210.0, -3.7573e-01, 1.902e-01, -1.0299e+00, 2.5785e+00, -3.6466e+00, 3.4634e+00, -2.3165e+00, 9.7982e-01, -1.9407e-01),
    8: (17.922, -3.2502e-01, 1.7068e-01, -7.3032e-01, 1.7407e+00, -1.5098e+00, -4.504e-02, 9.3742e-01, -5.7682e-01, 1.1296e-01),
    9: (-1387500000000000000000000000000.0, -2.3382e-01, 3.3936e-02, 2.2705e-01, -3.7703e-01, 3.0443e-01, -1.4461e-01, 4.6285e-02, -1.1e-02, 1.4961e-03),
    10: (32.024, -1.1819e-01, -7.4231e-02, 4.3755e-01, -8.6616e-01, 9.5639e-01, -6.1122e-01, 2.2658e-01, -4.5599e-02, 3.8714e-03),
    11: (-4.7984, -1.5267e-01, 1.9289e-01, -2.0879e-01, 1.7134e-01, -1.1184e-01, 6.0992e-02, -2.2662e-02, 4.5588e-03, -3.6756e-04),
    12: (-13.72, -3.1359e-01, 2.2475e-01, -9.1237e-02, -1.6607e-02, 4.2786e-02, -2.3611e-02, 6.4292e-03, -8.7339e-04, 4.6626e-05),
    13: (-4.2019, -2.2404e-01, 2.0664e-01, -1.4176e-01, 6.8438e-02, -2.2775e-02, 5.086e-03, -7.2741e-04, 6.0361e-05, -2.2151e-06),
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
