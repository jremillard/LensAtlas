"""US12164085B2/table-21: miniature camera lens, 5 elements, 3.51 mm, f/2.23. RayOptics 0.9.12.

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
EPD = 3.51 / 2.23
HALF_FIELD = 38.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.134, None),  # 1: stop
    (1.637, 0.911, (1.5444, 55.82)),
    (-19.41, 0.033, None),
    (10.329, 0.246, (1.661, 20.53)),
    (2.415, 0.3, None),  # 5
    (30.996, 0.518, (1.5444, 55.82)),
    (52.177, 0.353, None),
    (4.138, 0.463, (1.5444, 55.82)),
    (-1.917, 0.3, None),
    (-8.745, 0.354, (1.5346, 55.69)),  # 10
    (1.216, 0.374, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.232, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.40785, -1.2792e-02, 2.9665e-01, -3.5543e+00, 2.044e+01, -7.1496e+01, 1.5672e+02, -2.0921e+02, 1.551e+02, -4.8948e+01),
    3: (-245.76, -1.5398e-01, 5.5833e-01, -2.0019e+00, 1.5939e+01, -8.3951e+01, 2.3459e+02, -3.6843e+02, 3.149e+02, -1.1578e+02),
    4: (149.84, -1.7429e-01, 3.3791e-01, 7.1076e-02, 3.7903e+00, -3.8332e+01, 1.2586e+02, -2.1128e+02, 1.9053e+02, -7.5198e+01),
    5: (-29.891, 8.2905e-02, 5.6971e-01, -6.636e+00, 4.8625e+01, -2.2157e+02, 6.1467e+02, -1.0112e+03, 9.0648e+02, -3.4116e+02),
    6: (568.59, -2.0743e-01, 2.6091e-01, -3.0169e+00, 2.1737e+01, -8.7189e+01, 2.0611e+02, -2.8982e+02, 2.2531e+02, -7.4844e+01),
    7: (-912.8, -1.9597e-01, -6.23e-02, -8.2309e-02, 1.1909e+00, -3.6004e+00, 5.6928e+00, -5.1381e+00, 2.4988e+00, -5.0393e-01),
    8: (-27.085, 1.6787e-01, -6.0661e-01, 1.345e+00, -2.1229e+00, 2.1781e+00, -1.4592e+00, 6.0765e-01, -1.4001e-01, 1.3479e-02),
    9: (-0.013133, 4.2935e-01, -8.4169e-01, 1.3331e+00, -1.3387e+00, 8.3874e-01, -3.298e-01, 7.9529e-02, -1.0773e-02, 6.2836e-04),
    10: (15.039, -1.8104e-01, -2.8488e-01, 6.7075e-01, -5.4244e-01, 2.4214e-01, -6.5633e-02, 1.0814e-02, -1.0013e-03, 4.0131e-05),
    11: (-6.216, -1.7685e-01, 7.4318e-02, 1.6622e-02, -3.4693e-02, 1.7984e-02, -5.0718e-03, 8.3675e-04, -7.5615e-05, 2.8873e-06),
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
