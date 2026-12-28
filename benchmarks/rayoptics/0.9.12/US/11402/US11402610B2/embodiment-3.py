"""US11402610B2/embodiment-3: wide-angle lens, 6 elements, 3.226 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 3.226 / 2.05
HALF_FIELD = 45.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.02, None),  # 1: stop
    (5.304, 0.269, (1.5445, 55.99)),
    (7.554, 0.029, None),
    (2.116, 0.562, (1.5445, 55.99)),
    (-8.472, 0.156, None),  # 5
    (-45.076, 0.212, (1.6447, 22.48)),
    (4.53, 0.315, None),
    (-3.1, 0.374, (1.5352, 56.09)),
    (-1.95, 0.122, None),
    (-0.809, 0.288, (1.6713, 19.24)),  # 10
    (-1.134, 0.03, None),
    (1.028, 0.867, (1.5352, 56.09)),
    (1.044, 1.068, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (10.635, -1.6068e-01, -1.2383e-01, 4.8406e-02, 6.8786e-01, -1.5797e+00, 1.0672e+00, -2.6779e-02),
    3: (-127.9, -3.0005e-01, 2.3092e-01, -2.2305e-01, 1.0434e-02, 6.4914e-01, -1.1568e+00, 6.8083e-01),
    4: (-8.0837, -5.1548e-03, 1.454e-01, -8.8791e-02, -9.0034e-02, 6.9669e-03, 6.563e-02, 9.1391e-03),
    5: (-86.024, -7.2426e-03, -1.0176e-01, -1.8985e-01, 1.8739e-01, 1.3147e-03, -9.5279e-03, 2.9576e-02),
    6: (120.28, -1.4258e-01, -1.53e-01, -9.3256e-02, 2.1331e-01, 2.0629e-01, -1.918e-02, -1.3227e-01),
    7: (2.5997, -5.3085e-02, -7.6753e-02, 2.1125e-02, 8.5844e-02, 1.8365e-02, -4.8361e-02, 2.3026e-02),
    8: (-4.5785, -1.1229e-01, 3.5417e-02, 1.0996e-02, -4.4542e-02, -2.4508e-02, 7.7644e-02, -2.3077e-03),
    9: (1.4986, -1.0775e-01, 5.7844e-02, 2.4932e-02, 8.6233e-03, 1.2446e-02, 5.756e-03, -2.9464e-03),
    10: (-6.183, -2.0907e-03, 3.461e-03, 1.0259e-02, -1.7283e-03, -5.9926e-03, -2.2099e-03, 1.2957e-03),
    11: (-3.5397, 4.7171e-02, -1.5575e-02, -1.6149e-03, 2.4381e-04, 1.3798e-04, 1.7301e-05, -1.285e-05),
    12: (-7.0083, -7.1709e-02, 1.1068e-02, 1.3348e-04, -4.4804e-05, -6.4795e-06, -2.1621e-06, 3.5256e-07),
    13: (-4.3488, -3.9481e-02, 7.1621e-03, -9.3263e-04, 5.4282e-05, -6.8201e-07, -1.1964e-07, 8.4005e-09),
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
