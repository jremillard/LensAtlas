"""US11262550B2/embodiment-3: miniature camera lens, 6 elements, 3.627 mm, f/1.79. RayOptics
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
EPD = 3.627 / 1.79
HALF_FIELD = 40.035

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.244, None),  # 1: stop
    (2.028, 0.552, (1.5444, 55.82)),
    (2.359, 0.251, None),
    (6.888, 0.22, (1.67, 19.39)),
    (2.443, 0.037, None),  # 5
    (2.441, 0.79, (1.5444, 55.82)),
    (-7.35, 0.086, None),
    (1.631, 0.286, (1.615, 25.92)),
    (2.246, 0.753, None),
    (7.339, 0.678, (1.5444, 55.82)),  # 10
    (12.251, 0.474, None),
    (2.46, 0.379, (1.5346, 55.69)),
    (1.258, 0.513, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.005, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.74415, 1.1704e-02, -5.3189e-02, 1.7266e-01, -3.2106e-01, 3.5084e-01, -2.3516e-01, 9.685e-02, -2.2777e-02, 2.3304e-03),
    3: (2.3533, -2.0342e-02, -6.6081e-02, 3.0827e-01, -1.0202e+00, 1.8306e+00, -1.9464e+00, 1.2147e+00, -4.2109e-01, 6.4679e-02),
    4: (-0.8988, -1.3695e-01, 2.0001e-01, -4.3786e-01, 4.1652e-01, 3.8568e-02, -5.0723e-01, 4.7895e-01, -1.8425e-01, 2.5884e-02),
    5: (0.033319, -3.047e-01, 7.5512e-01, -2.0466e+00, 4.2518e+00, -6.5979e+00, 7.2267e+00, -5.1395e+00, 2.0972e+00, -3.6954e-01),
    6: (3.04, -2.6318e-01, 6.6155e-01, -1.9577e+00, 4.4349e+00, -7.3067e+00, 8.1013e+00, -5.6371e+00, 2.2054e+00, -3.6988e-01),
    7: (29.932, -3.4799e-01, 5.2718e-01, -1.9079e-01, -1.179e+00, 2.8544e+00, -3.2162e+00, 2.0205e+00, -6.8008e-01, 9.5734e-02),
    8: (-0.46188, -2.3564e-01, 3.1633e-01, -3.1425e-01, 2.2349e-01, -1.2002e-01, 4.9623e-02, -1.5344e-02, 3.0814e-03, -2.8592e-04),
    9: (0.19134, 7.2778e-02, -2.9347e-01, 5.5074e-01, -6.2669e-01, 4.5547e-01, -2.1233e-01, 6.087e-02, -9.6646e-03, 6.4187e-04),
    10: (-16.507, 3.6909e-02, -6.4975e-02, 3.3432e-02, -1.4859e-02, 4.732e-03, -1.1608e-03, 2.0558e-04, -2.0894e-05, 8.6513e-07),
    11: (24.041, 9.2895e-02, -8.3285e-02, 4.5133e-02, -1.9069e-02, 6.0567e-03, -1.3528e-03, 1.9687e-04, -1.6624e-05, 6.1571e-07),
    12: (-0.63485, -1.7263e-01, 5.1467e-02, -5.3325e-03, -9.4839e-04, 3.998e-04, -6.2021e-05, 5.1686e-06, -2.2287e-07, 3.8542e-09),
    13: (-0.9153, -2.3539e-01, 1.0761e-01, -3.8032e-02, 9.2426e-03, -1.4796e-03, 1.5075e-04, -9.3333e-06, 3.1779e-07, -4.5378e-09),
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
