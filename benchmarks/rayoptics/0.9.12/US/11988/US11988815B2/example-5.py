"""US11988815B2/example-5: wide-angle lens, 6 elements, 2.9 mm, f/2. RayOptics 0.9.12.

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
EPD = 2.9 / 2
HALF_FIELD = 48.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.067, None),  # 1: stop
    (2.1025, 0.4347, (1.535, 55.69)),
    (10.3375, 0.2914, None),
    (-100.0, 0.4699, (1.535, 55.69)),
    (-3.9129, 0.2406, None),  # 5
    (-1.4624, 0.2564, (1.671, 19.24)),
    (-3.761, 0.0854, None),
    (12.323, 0.6493, (1.544, 55.93)),
    (-1.7617, 0.0689, None),
    (-14.0899, 0.323, (1.671, 19.24)),  # 10
    (13.1476, 0.1156, None),
    (0.8037, 0.3982, (1.614, 25.59)),
    (0.6403, 0.5825, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.4228, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.835732, -8.795405e-02, 5.605986e-01, -7.724713e+00, 4.870782e+01, -1.763733e+02, 3.679086e+02, -4.163666e+02, 2.064688e+02, -1.350499e+01),
    3: (0.0, -1.028361e-01, 1.412899e-01, -3.084596e+00, 2.148982e+01, -8.738955e+01, 2.091941e+02, -2.936265e+02, 2.23932e+02, -7.177253e+01),
    4: (0.0, -2.267032e-01, 1.310844e+00, -8.857933e+00, 3.16002e+01, -6.777737e+01, 8.487139e+01, -5.950615e+01, 2.175801e+01, -3.891827e+00),
    5: (0.0, -5.386461e-02, -1.376015e+00, 1.073946e+01, -4.587549e+01, 1.157646e+02, -1.801646e+02, 1.693084e+02, -8.754735e+01, 1.899342e+01),
    6: (0.0, -1.21953e-01, -1.469762e+00, 1.073639e+01, -3.895026e+01, 8.578546e+01, -1.196706e+02, 1.043039e+02, -5.166447e+01, 1.100841e+01),
    7: (0.0, -1.011131e-01, -2.171188e-01, 1.434662e+00, -5.270274e+00, 1.026592e+01, -1.132242e+01, 7.279304e+00, -2.558553e+00, 3.806203e-01),
    8: (0.0, 5.740466e-02, 6.743133e-01, -2.27438e+00, 3.500943e+00, -3.305442e+00, 2.001114e+00, -7.55854e-01, 1.621532e-01, -1.510583e-02),
    9: (0.0, 2.857163e-01, 2.745173e-01, -7.818676e-01, 7.369774e-01, -3.979265e-01, 1.354511e-01, -2.867159e-02, 3.428216e-03, -1.752809e-04),
    10: (-1.08695, 6.82572e-01, -9.849375e-01, 8.768449e-01, -5.722114e-01, 2.637195e-01, -8.038457e-02, 1.508079e-02, -1.55902e-03, 6.751617e-05),
    11: (0.0, 4.003715e-01, -5.116631e-01, 3.343633e-01, -1.561436e-01, 5.629716e-02, -1.486698e-02, 2.56321e-03, -2.490261e-04, 1.01904e-05),
    12: (-2.668035, -1.191173e-01, -8.84836e-02, 1.381887e-01, -1.020222e-01, 4.44798e-02, -1.147852e-02, 1.721078e-03, -1.387605e-04, 4.656965e-06),
    13: (-2.310548, -1.903568e-01, 8.67285e-02, -1.991967e-02, -7.666669e-04, 1.722635e-03, -4.568404e-04, 5.875321e-05, -3.865665e-06, 1.044548e-07),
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
