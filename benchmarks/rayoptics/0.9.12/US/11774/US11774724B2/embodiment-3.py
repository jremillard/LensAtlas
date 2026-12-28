"""US11774724B2/embodiment-3: miniature camera lens, 9 elements, 7.357 mm, f/1.95. RayOptics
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
EPD = 7.357 / 1.95
HALF_FIELD = 38.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.5, None),  # 1: stop
    (3.45, 0.374, (1.5444, 55.82)),
    (4.099, 0.154, None),
    (4.616, 0.747, (1.5444, 55.82)),
    (-73.437, 0.036, None),  # 5
    (5.208, 0.271, (1.661, 20.53)),
    (3.439, 0.991, None),
    (-37.551, 1.059, (1.5444, 55.82)),
    (-5.292, 0.083, None),
    (-9.631, 0.22, (1.5835, 30.27)),  # 10
    (135.338, 0.307, None),
    (-16.282, 0.807, (1.5444, 55.82)),
    (-14.231, 0.115, None),
    (6.345, 1.393, (1.5444, 55.82)),
    (9.599, 0.28, None),  # 15
    (5.436, 0.463, (1.5661, 37.71)),
    (5.941, 0.946, None),
    (4.618, 0.321, (1.5444, 55.82)),
    (2.132, 0.525, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.59617, 6.0638e-03, -1.5499e-02, 1.9487e-02, -1.5496e-02, 7.9764e-03, -2.645e-03, 5.4251e-04, -6.2162e-05, 3.0109e-06),
    3: (-1.1461, 2.8105e-03, -2.0092e-02, 2.1851e-02, -1.5373e-02, 7.1962e-03, -2.1883e-03, 4.1091e-04, -4.1675e-05, 1.6251e-06),
    4: (2.4813, -5.1445e-03, -8.4734e-03, 4.2003e-03, -2.8942e-04, -1.0588e-03, 6.8423e-04, -1.9995e-04, 3.0033e-05, -1.8797e-06),
    5: (-99.0, -5.3778e-03, 1.7539e-03, 1.7593e-03, -3.5466e-03, 2.2855e-03, -7.8904e-04, 1.575e-04, -1.7264e-05, 8.2908e-07),
    6: (-14.72, -1.2959e-02, 6.613e-03, 1.8936e-03, -4.8439e-03, 3.1551e-03, -1.0772e-03, 2.0727e-04, -2.1131e-05, 8.8171e-07),
    7: (-6.025, -4.6911e-03, 2.6598e-03, 3.271e-03, -4.0917e-03, 2.2883e-03, -7.1132e-04, 1.2468e-04, -1.116e-05, 3.7007e-07),
    8: (64.599, -9.2454e-03, 3.9731e-03, -7.7825e-03, 6.7928e-03, -3.6773e-03, 1.2369e-03, -2.4951e-04, 2.7665e-05, -1.2908e-06),
    9: (3.5367, 1.7581e-02, -3.0151e-02, 2.0046e-02, -8.9406e-03, 2.7787e-03, -5.8716e-04, 8.0263e-05, -6.4072e-06, 2.2859e-07),
    10: (-28.646, -2.6289e-03, -2.357e-02, 1.7979e-02, -7.4217e-03, 2.1261e-03, -4.2735e-04, 5.5919e-05, -4.1963e-06, 1.3598e-07),
    11: (99.0, -2.4942e-02, 2.5295e-03, 1.3584e-03, -8.6706e-04, 4.0058e-04, -1.1788e-04, 1.9354e-05, -1.6356e-06, 5.5895e-08),
    12: (23.16, 1.0394e-03, -4.267e-04, 1.8465e-04, -5.5332e-04, 3.4714e-04, -9.6339e-05, 1.3903e-05, -1.0245e-06, 3.0551e-08),
    13: (18.187, -1.5171e-03, 1.3096e-03, -7.4788e-05, -3.1529e-04, 1.4303e-04, -2.8855e-05, 3.0771e-06, -1.6825e-07, 3.7268e-09),
    14: (-3.0147, -1.0751e-02, 1.827e-03, -8.3207e-04, 1.939e-04, -3.2847e-05, 4.2329e-06, -3.7105e-07, 1.5498e-08, -1.0047e-10),
    15: (-42.462, 9.3265e-03, -2.0737e-03, 1.0046e-04, 2.0167e-05, -4.2681e-06, 3.7485e-07, -1.7713e-08, 4.3619e-10, -4.3975e-12),
    16: (0.1699, -1.695e-03, -1.9487e-03, 5.7995e-05, 5.5346e-05, -1.0969e-05, 9.9611e-07, -4.9365e-08, 1.2911e-09, -1.3993e-11),
    17: (-18.961, 1.151e-02, -5.3223e-03, 8.4069e-04, -8.368e-05, 5.5803e-06, -2.4194e-07, 6.4866e-09, -9.7329e-11, 6.1931e-13),
    18: (-66.748, -4.0664e-02, 7.922e-03, -1.2105e-03, 1.3323e-04, -9.3899e-06, 4.127e-07, -1.0999e-08, 1.633e-10, -1.0397e-12),
    19: (-9.9896, -1.8524e-02, 2.7429e-03, -3.1672e-04, 2.8918e-05, -1.8978e-06, 8.2608e-08, -2.227e-09, 3.3512e-11, -2.1519e-13),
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
