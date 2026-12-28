"""US10948694B2/embodiment-2: miniature camera lens, 6 elements, 3.541 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.541 / 2.2
HALF_FIELD = 39.77

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.549, 0.215, (1.6713, 19.24)),
    (1.246, 0.058, None),
    (1.607, 0.503, (1.5445, 55.99)),
    (8.912, 0.149, None),  # 5
    (2.097, 0.231, (1.5445, 55.99)),
    (2.825, 0.369, None),
    (-5.45, 0.375, (1.5352, 56.09)),
    (-2.332, 0.265, None),
    (-0.836, 0.326, (1.8081, 22.76)),  # 10
    (-1.201, 0.03, None),
    (1.56, 1.039, (1.5352, 56.09)),
    (1.388, 0.831, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.61826, -9.7728e-02, 4.9522e-02, -1.0755e-01, -3.5408e-02, 6.9372e-02, 1.5128e-01, -1.7268e-01),
    3: (-1.6944, -1.0788e-01, 2.2771e-01, -2.3382e-01, -3.3253e-01, 3.1518e-01, 5.3542e-01, -5.5542e-01),
    4: (1.2702, -1.4875e-01, 2.0108e-01, -2.2007e-01, -1.7518e-01, 9.5541e-02, 2.4308e-01, -2.0139e-01),
    5: (-350.0, -1.5387e-01, 5.0569e-02, -2.162e-02, 5.4371e-02, -8.1552e-02, -1.3424e-01, 1.829e-01),
    6: (-3.4151, -1.9123e-01, -5.4773e-03, -6.0717e-02, 1.3675e-01, 3.2434e-02, -2.509e-01, 2.1649e-01),
    7: (-0.45966, -8.327e-02, -1.2162e-01, 9.0525e-03, 1.2863e-01, -9.5696e-02, -7.0009e-02, 9.1631e-02),
    8: (0.0, -1.6311e-01, 5.8655e-03, -6.4037e-02, -3.1243e-02, 2.9583e-02, 2.3414e-02, -1.5111e-02),
    9: (3.1603, -1.2249e-01, 2.4576e-02, 1.7424e-02, -1.8678e-02, 1.0106e-02, 1.2514e-02, 5.0705e-03),
    10: (-4.266, -7.9622e-02, -1.18e-02, -2.1066e-02, 9.561e-03, 7.9446e-03, -7.9047e-03, -1.5758e-03),
    11: (-3.6323, -2.7457e-03, -2.6557e-02, 3.0327e-03, 1.6843e-03, 5.8419e-04, 4.27e-04, -2.4159e-05),
    12: (-10.327, -1.1513e-01, 1.9151e-02, 3.6615e-04, -3.667e-05, -2.8658e-05, -1.5757e-05, 3.7603e-06),
    13: (-5.2773, -4.7298e-02, 9.9784e-03, -1.601e-03, 9.9249e-05, -1.4409e-06, -1.8526e-07, 5.5746e-09),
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
