"""US11880019B2/embodiment-3: miniature camera lens, 8 elements, 5.332 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.332 / 2
HALF_FIELD = 24.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.519, None),  # 1: stop
    (1.744, 0.65, (1.5444, 55.82)),
    (12.96, 0.05, None),
    (5.288, 0.204, (1.5444, 55.82)),
    (8.189, 0.052, None),  # 5
    (20.446, 0.229, (1.6701, 19.39)),
    (3.642, 0.169, None),
    (-65.348, 0.286, (1.5444, 55.82)),
    (34.802, 0.221, None),
    (4.613, 0.36, (1.64, 23.54)),  # 10
    (5.489, 0.369, None),
    (-10.127, 0.242, (1.6701, 19.39)),
    (-8.562, 0.326, None),
    (-14.63, 0.25, (1.5444, 55.82)),
    (-5.773, 0.793, None),  # 15
    (-2.905, 0.4, (1.5346, 55.69)),
    (16.849, 0.297, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.0109, 1.694e-02, -8.7028e-03, 6.5551e-02, -1.7264e-01, 2.6872e-01, -2.59e-01, 1.4975e-01, -4.7542e-02, 6.3125e-03),
    3: (37.192, 1.1024e-02, -2.0467e-03, -1.9246e-03, -9.8004e-04, -6.1059e-04, -2.4387e-04, 2.6584e-04, 8.2102e-06, 1.6787e-05),
    4: (0.35663, 2.1313e-03, -3.7904e-03, -5.5363e-03, -2.3325e-03, 3.8775e-04, 1.0659e-03, 4.2995e-04, 1.8157e-05, 2.9891e-05),
    5: (-138.85, -5.4164e-02, 1.9001e-01, -4.0908e-01, 6.3062e-01, -7.2488e-01, 6.2338e-01, -3.5674e-01, 1.1562e-01, -1.5714e-02),
    6: (-1000.0, -5.7512e-02, 2.9291e-01, -6.0966e-01, 9.3821e-01, -1.0603e+00, 9.0394e-01, -5.2809e-01, 1.7866e-01, -2.6015e-02),
    7: (2.7283, -3.8988e-02, 2.1063e-01, -4.7008e-01, 1.0143e+00, -1.712e+00, 2.281e+00, -1.9565e+00, 9.039e-01, -1.7242e-01),
    8: (-805.34, 1.7197e-02, 1.6647e-01, -3.6147e-01, 9.1544e-01, -1.4423e+00, 1.5999e+00, -1.1511e+00, 4.4991e-01, -6.9649e-02),
    9: (728.04, 5.3952e-03, 1.2577e-01, -2.2521e-02, -3.0483e-01, 1.3774e+00, -2.9731e+00, 3.5577e+00, -2.2326e+00, 5.7162e-01),
    10: (-22.933, -1.1214e-01, 9.247e-02, -3.7324e-01, 1.3537e+00, -3.219e+00, 4.9176e+00, -4.5936e+00, 2.3738e+00, -5.2325e-01),
    11: (-20.715, -1.2577e-01, 4.5697e-02, -3.2577e-01, 1.1045e+00, -2.2362e+00, 2.7739e+00, -2.0692e+00, 8.4789e-01, -1.4748e-01),
    12: (-8.7766, -8.9081e-02, -2.2046e-01, 8.1556e-01, -2.3366e+00, 4.2609e+00, -4.8868e+00, 3.3837e+00, -1.2893e+00, 2.0808e-01),
    13: (22.351, -8.011e-02, -1.014e-01, 2.7801e-01, -4.6313e-01, 5.471e-01, -4.3429e-01, 2.1254e-01, -5.5776e-02, 5.8941e-03),
    14: (-991.92, -1.1291e-01, -5.9082e-02, 3.355e-02, 8.8322e-02, -1.9182e-01, 1.9277e-01, -1.1056e-01, 3.3353e-02, -3.9897e-03),
    15: (3.5515, -1.0248e-02, -1.1922e-01, 1.4717e-01, -1.2052e-01, 7.5567e-02, -3.2165e-02, 8.0676e-03, -1.0244e-03, 5.2175e-05),
    16: (-3.5888, -7.7608e-02, 2.4645e-02, -3.3959e-03, 4.4793e-04, -1.0031e-04, 3.4116e-05, -3.5898e-06, 1.3292e-07, -3.6041e-08),
    17: (-999.91, -6.5748e-02, 1.7617e-02, -4.1626e-03, 7.4807e-04, -1.4231e-04, 2.56e-05, -2.9741e-06, 2.0189e-07, 1.3576e-10),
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
