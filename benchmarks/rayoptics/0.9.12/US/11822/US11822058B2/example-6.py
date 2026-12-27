"""US11822058B2/example-6: wide-angle lens, 6 elements, 1.29 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.29 / 2.44
HALF_FIELD = 80.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.3506, (1.544, 55.93)),  # 1
    (0.6955, 0.3249, None),
    (0.7842, 0.2473, (1.639, 23.52)),
    (0.9233, 0.3613, None),
    (0.0, -0.0096, None),  # 5: stop
    (3.1524, 0.4499, (1.544, 55.93)),
    (-0.9716, 0.02, None),
    (-647.0146, 0.5273, (1.535, 55.69)),
    (-0.9393, 0.1048, None),
    (-1.6181, 0.2676, (1.661, 20.37)),  # 10
    (4.3741, 0.1921, None),
    (1.4455, 0.5043, (1.535, 55.69)),
    (1.8105, 0.7, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.0794, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.177001e-02, -1.377109e-02, 2.463353e-03, 1.755343e-05, -2.926619e-05, 1.199741e-06, -4.016891e-07),
    2: (-1.124941, -1.061067e-01, -7.112523e-01, 2.340589e+00, -3.240243e+00, 9.915731e-01, 2.331107e+00, -1.643059e+00),
    3: (0.0, -2.80934e-01, -1.138262e+00, 2.471141e+00, -3.312065e+00, -6.769967e+00, 1.347531e+01, -1.462871e+01),
    4: (0.0, 7.907837e-01, -2.930808e+00, 3.371021e+01, -7.529146e+00, -1.016201e+03, 5.844856e+03, -1.090793e+04),
    6: (0.0, 8.628675e-02, 4.531063e-01, -1.549624e+00, 1.318071e+00, 3.259185e+01, -1.281205e+02, 1.293895e+02),
    7: (0.0, 3.617064e-01, -7.426238e-01, 1.197321e+00, -1.859018e+01, 3.064104e+01, 1.000284e+02, -1.772001e+02),
    8: (0.0, 3.445906e-01, -2.568728e-01, -1.607711e+00, 2.208234e+00, -1.400261e+00, -5.503477e+00, 1.101734e+01),
    9: (0.0, 4.939367e-02, 9.12014e-01, -1.414432e-03, 1.070071e-01, -2.075639e+00, -5.730341e+00, 1.213549e+01),
    10: (2.240324, 1.243502e-01, 1.01813e-02, -1.25278e+00, 2.646281e+00, -7.344162e-01, -2.116262e+00, 1.564196e+00),
    11: (0.0, 5.113671e-02, -1.565775e-01, 1.892678e-02, 9.1501e-02, 7.749821e-02, -1.995168e-01, 7.648004e-02),
    12: (0.0, -5.505541e-01, 3.899083e-01, -1.994064e-01, 4.60647e-02, -2.518405e-02, 2.307903e-02, -5.623237e-03),
    13: (0.7177213, -2.869099e-01, 2.805043e-02, 3.603741e-02, -3.496607e-02, -1.05066e-03, 6.838769e-03, -1.970665e-03),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
