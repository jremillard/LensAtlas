"""US11372205B2/embodiment-2: miniature camera lens, 6 elements, 3.5 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.5 / 1.8
HALF_FIELD = 41.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.255, None),  # 1: stop
    (1.965, 0.29, (1.5445, 55.99)),
    (2.335, 0.074, None),
    (1.646, 0.22, (1.6614, 20.41)),
    (1.532, 0.091, None),  # 5
    (2.575, 0.621, (1.5445, 55.99)),
    (-845.951, 0.35, None),
    (18.61, 0.25, (1.6355, 23.97)),
    (4.601, 0.22, None),
    (-11.658, 1.075, (1.5445, 55.99)),  # 10
    (-1.029, 0.32, None),
    (-25.0, 0.468, (1.5352, 56.12)),
    (1.112, 0.555, None),
    (0.0, 0.2, (1.5168, 64.17)),
    (0.0, 0.266, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.3684, -2.1315e-02, 9.8338e-03, -2.8617e-02, 1.5718e-02, 0.0, 0.0, 0.0),
    3: (-7.2894, -6.5421e-02, 1.1914e-01, -1.019e-01, 6.1374e-02, 0.0, 0.0, 0.0),
    4: (0.47638, -2.5197e-01, 1.1061e-01, -1.555e-01, 2.4446e-01, -1.7976e-01, 4.5453e-02, 0.0),
    5: (-1.2258, -8.4582e-02, -8.0686e-02, 1.441e-01, -7.538e-02, 0.0, 0.0, 0.0),
    6: (-2.8834, 1.9205e-02, -1.071e-02, -6.3909e-02, 7.3739e-02, -4.1736e-02, 0.0, 0.0),
    7: (60.0, -6.1106e-02, -4.8359e-03, -1.459e-02, -2.9264e-02, 3.5799e-02, -1.3554e-02, 0.0),
    8: (-10.0, -3.1478e-01, 2.586e-01, -5.2874e-01, 5.7294e-01, -2.5203e-01, 3.1835e-02, 0.0),
    9: (-10.072, -2.6988e-01, 3.4883e-01, -5.475e-01, 5.2304e-01, -2.3507e-01, 3.9481e-02, 0.0),
    10: (-10.0, -7.6009e-02, 1.2761e-01, -1.8828e-01, 1.1898e-01, -2.7823e-02, 0.0, 0.0),
    11: (-4.1995, -1.618e-01, 1.6498e-01, -1.5163e-01, 9.8104e-02, -4.1634e-02, 1.0439e-02, -1.1108e-03),
    12: (-10.0, -7.4702e-02, 1.3553e-02, 7.2372e-04, -2.4748e-04, 1.505e-06, 1.0722e-06, 0.0),
    13: (-5.3118, -5.6033e-02, 2.079e-02, -6.1078e-03, 1.2516e-03, -1.6926e-04, 1.3084e-05, -4.2606e-07),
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
