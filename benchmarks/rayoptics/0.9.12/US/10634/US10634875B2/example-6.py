"""US10634875B2/example-6: miniature camera lens, 6 elements, 4.47 mm, f/1.84. RayOptics 0.9.12.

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
EPD = 4.47 / 1.84
HALF_FIELD = 39.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.331, None),  # 1: stop
    (1.9671, 0.829, (1.5443, 55.86)),
    (6.7229, 0.08, None),
    (-96.8452, 0.231, (1.6503, 21.54)),
    (5.6857, 0.237, None),  # 5
    (1.9658, 0.34, (1.5348, 55.66)),
    (3.566, 0.763, None),
    (-5.5301, 0.561, (1.5443, 55.86)),
    (-2.2414, 0.045, None),
    (5.2755, 0.638, (1.5348, 55.66)),  # 10
    (1.8643, 0.3993, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.6406, None),
    (-3.9589, 0.395, (1.5348, 55.66)),
    (0.0, 0.02, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.6554083, 2.910972e-03, -1.975126e-03, -2.223977e-03, -2.242683e-03, -7.87683e-04, 0.0, 0.0),
    3: (0.0, -1.190573e-01, 9.450389e-02, -8.241565e-02, 3.997493e-02, -8.619196e-03, 0.0, 0.0),
    4: (0.0, -2.09885e-01, 4.492841e-01, -4.861341e-01, 3.23884e-01, -1.170813e-01, 1.773051e-02, 0.0),
    5: (0.0, -2.123274e-01, 4.865837e-01, -5.140692e-01, 3.293532e-01, -1.128444e-01, 1.567284e-02, 0.0),
    6: (0.0, -1.630617e-01, 1.721073e-01, -2.654728e-01, 3.005246e-01, -2.247849e-01, 9.434337e-02, -1.575327e-02),
    7: (0.0, -2.381408e-02, -1.311605e-02, 1.123472e-02, -4.103204e-02, 5.738538e-02, -3.568078e-02, 9.130114e-03),
    8: (3.492225, 5.167925e-02, -8.446293e-02, 1.412327e-01, -1.882096e-01, 1.394353e-01, -5.32469e-02, 7.979448e-03),
    9: (-3.686693, 8.351729e-02, -1.083386e-01, 5.349889e-02, -2.278143e-03, -6.80359e-03, 2.257518e-03, -2.303553e-04),
    10: (0.0, -2.037129e-02, -1.06604e-01, 7.414793e-02, -2.329516e-02, 4.016764e-03, -3.664283e-04, 1.336379e-05),
    11: (-2.719974, -7.21208e-02, 1.641875e-02, -1.699682e-03, -2.293455e-04, 9.382161e-05, -1.175975e-05, 5.488067e-07),
    14: (0.0, 3.44421e-02, -3.530545e-03, 1.293996e-04, 1.07806e-05, -1.010446e-06, 4.671891e-09, 1.287345e-09),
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
