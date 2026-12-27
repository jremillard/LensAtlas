"""US11543631B2/embodiment-2: wide-angle lens, 5 elements, 1.949 mm, f/2.07. RayOptics 0.9.12.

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
EPD = 1.949 / 2.07
HALF_FIELD = 48.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.572, None),  # 1: stop
    (2.781, 0.332, (1.6359, 23.82)),
    (2.239, 0.24, None),
    (8.462, 0.75, (1.545, 55.81)),
    (-1.124, 0.05, None),  # 5
    (-3.03, 0.22, (1.661, 20.53)),
    (6.121, 0.175, None),
    (-2.73, 0.919, (1.545, 55.81)),
    (-0.83, 0.04, None),
    (0.727, 0.316, (1.6153, 25.94)),  # 10
    (0.469, 0.637, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.411, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-20.792, 3.2986e-01, 2.4322e-01, -3.3218e+00, 1.9649e+01, -6.887e+01, 1.5265e+02, -2.0885e+02, 1.6131e+02, -5.4191e+01),
    3: (-49.804, 1.1692e+00, -6.1779e+00, 7.5834e+01, -7.0724e+02, 4.4523e+03, -1.7995e+04, 4.4692e+04, -6.199e+04, 3.6481e+04),
    4: (-13.884, -4.3954e-02, 4.0426e+00, -1.171e+02, 1.8688e+03, -1.8392e+04, 1.1231e+05, -4.1418e+05, 8.4135e+05, -7.1994e+05),
    5: (-3.1485, 1.4549e+00, -1.7595e+01, 1.2078e+02, -5.7067e+02, 1.8172e+03, -3.8863e+03, 5.3607e+03, -4.3068e+03, 1.5289e+03),
    6: (11.427, 1.8026e+00, -1.7326e+01, 1.0246e+02, -4.0271e+02, 1.0588e+03, -1.8572e+03, 2.0807e+03, -1.3363e+03, 3.7314e+02),
    7: (34.975, 6.3854e-01, -5.798e+00, 2.5088e+01, -6.9775e+01, 1.3016e+02, -1.6353e+02, 1.3269e+02, -6.2715e+01, 1.3104e+01),
    8: (5.7126, 7.0133e-01, -3.113e+00, 9.8937e+00, -2.4734e+01, 4.6976e+01, -5.9386e+01, 4.5254e+01, -1.845e+01, 3.0158e+00),
    9: (-1.2059, -3.091e-02, 1.1816e+00, -5.1037e+00, 1.0927e+01, -1.3849e+01, 1.0516e+01, -4.4951e+00, 9.4731e-01, -6.928e-02),
    10: (-5.1565, 2.32e-01, -8.7693e-01, 1.1505e+00, -9.6531e-01, 5.4158e-01, -1.9561e-01, 4.1241e-02, -4.0862e-03, 8.5695e-05),
    11: (-2.7007, -6.4641e-02, -2.0333e-01, 3.3324e-01, -2.855e-01, 1.5571e-01, -5.5263e-02, 1.2294e-02, -1.5536e-03, 8.5045e-05),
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
