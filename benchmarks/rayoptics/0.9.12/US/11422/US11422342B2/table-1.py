"""US11422342B2/table-1: miniature camera lens, 6 elements, 3.354 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.354 / 1.8
HALF_FIELD = 42.545

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.285, None),  # 1: stop
    (1.538, 0.501, (1.5463, 55.99)),
    (3.173, 0.086, None),
    (2.408, 0.23, (1.6672, 20.41)),
    (1.993, 0.203, None),  # 5
    (4.927, 0.319, (1.5463, 55.99)),
    (12.274, 0.161, None),
    (4.397, 0.314, (1.6403, 23.97)),
    (2.957, 0.133, None),
    (-7.93, 0.79, (1.5463, 55.99)),  # 10
    (-0.88, 0.203, None),
    (-18.432, 0.42, (1.537, 56.12)),
    (0.983, 0.555, None),
    (0.0, 0.2, (1.5168, 64.17)),
    (0.0, 0.306, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.46273, -2.4393e-02, 5.9971e-02, -3.2179e-01, 9.4729e-01, -1.585e+00, 1.3492e+00, -4.684e-01),
    3: (-36.037, -9.9086e-02, 5.1092e-02, 6.2306e-01, -2.4127e+00, 4.0973e+00, -3.4117e+00, 1.0787e+00),
    4: (-2.7949, -3.3419e-01, 1.7733e-01, 1.3261e+00, -4.608e+00, 7.1907e+00, -5.5622e+00, 1.6593e+00),
    5: (-2.6814, -1.6321e-01, 9.5186e-02, 7.0039e-01, -2.0939e+00, 2.8967e+00, -2.0381e+00, 5.7963e-01),
    6: (-10.983, -2.6974e-02, -2.577e-01, 7.3633e-01, -1.2906e+00, 9.2511e-01, -5.9094e-01, 4.4649e-01),
    7: (96.804, -6.7882e-02, -7.2186e-01, 3.3478e+00, -8.0542e+00, 1.0453e+01, -7.2723e+00, 2.1664e+00),
    8: (7.2921, -3.3196e-01, -8.0991e-02, 6.13e-01, -8.0606e-01, 3.7288e-01, 8.8099e-02, -9.4498e-02),
    9: (-65.85, 5.6395e-02, -5.8763e-01, 1.0825e+00, -1.2293e+00, 8.8511e-01, -3.4616e-01, 5.4502e-02),
    10: (25.231, 5.3958e-02, -4.6238e-02, -1.662e-01, 2.7194e-01, -1.4479e-01, 3.0537e-02, -1.8113e-03),
    11: (-4.4056, -2.3988e-01, 4.0667e-01, -5.2322e-01, 4.1614e-01, -1.7385e-01, 3.5845e-02, -2.9106e-03),
    12: (71.003, -1.545e-01, 6.9907e-02, -5.8379e-02, 3.961e-02, -1.2684e-02, 1.8957e-03, -1.0847e-04),
    13: (-6.696, -1.0549e-01, 5.3831e-02, -2.2366e-02, 5.8723e-03, -9.0876e-04, 7.3519e-05, -2.2825e-06),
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
