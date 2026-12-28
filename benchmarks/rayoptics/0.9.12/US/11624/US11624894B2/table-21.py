"""US11624894B2/table-21: miniature camera lens, 7 elements, 5.035 mm, f/1.4. RayOptics 0.9.12.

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
EPD = 5.035 / 1.4
HALF_FIELD = 38.005

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.891, None),  # 1: stop
    (2.183, 1.116, (1.5357, 74.638)),
    (5.741, 0.233, None),
    (3.062, 0.27, (1.67, 19.392)),
    (2.763, 0.438, None),  # 5
    (179.804, 0.634, (1.5444, 55.815)),
    (-8.371, 0.03, None),
    (96.914, 0.32, (1.64, 23.535)),
    (8.303, 0.296, None),
    (-36.593, 0.386, (1.661, 20.53)),  # 10
    (14.319, 0.081, None),
    (2.321, 0.542, (1.6153, 25.936)),
    (19.81, 0.569, None),
    (39.56, 0.362, (1.6153, 25.936)),
    (2.129, 0.569, None),  # 15
    (0.0, 0.21, (1.5168, 64.167)),
    (0.0, 0.124, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.099035, 1.7738e-04, 2.2118e-03, -6.214e-03, 9.4812e-03, -8.2142e-03, 4.2481e-03, -1.3075e-03, 2.2161e-04, -1.6111e-05),
    3: (8.7559, -3.298e-02, 1.0767e-02, -1.1006e-02, 1.3255e-02, -1.1889e-02, 6.6456e-03, -2.2416e-03, 4.1742e-04, -3.3334e-05),
    4: (2.1601, -7.6394e-02, 1.1955e-02, -2.7899e-02, 6.1122e-02, -6.5756e-02, 4.1853e-02, -1.6028e-02, 3.4131e-03, -3.1198e-04),
    5: (2.3479, -5.4835e-02, -1.5959e-02, 3.606e-02, -5.3264e-02, 7.0122e-02, -6.3009e-02, 3.4507e-02, -1.0389e-02, 1.3248e-03),
    6: (0.0, -8.4833e-04, -1.4242e-02, -1.1916e-02, 4.7234e-02, -7.8784e-02, 7.162e-02, -3.6969e-02, 1.0191e-02, -1.1577e-03),
    7: (-14.777, -1.2669e-01, 2.8732e-01, -5.8092e-01, 8.2447e-01, -8.1753e-01, 5.3237e-01, -2.1387e-01, 4.7949e-02, -4.5942e-03),
    8: (0.0, -1.9283e-01, 2.9304e-01, -5.1334e-01, 7.0711e-01, -6.9311e-01, 4.4689e-01, -1.7734e-01, 3.9128e-02, -3.6743e-03),
    9: (-62.999, -6.8171e-02, 2.0925e-02, -2.143e-02, 2.755e-02, -2.5786e-02, 1.4954e-02, -5.1471e-03, 9.5761e-04, -7.3203e-05),
    10: (38.969, 3.9765e-02, -3.281e-02, -8.4334e-03, 3.3022e-02, -3.1707e-02, 1.6201e-02, -4.7207e-03, 7.3065e-04, -4.6131e-05),
    11: (-621.96, -6.5912e-02, 1.4146e-02, 7.7866e-03, -9.9552e-03, 4.7127e-03, -1.1684e-03, 1.5963e-04, -1.1399e-05, 3.324e-07),
    12: (-0.7127, -9.4376e-02, 2.6693e-02, -2.0089e-02, 6.2222e-03, -4.3392e-04, -1.3383e-04, 3.0889e-05, -2.4838e-06, 7.2668e-08),
    13: (42.064, 4.7832e-02, -4.1947e-02, 9.1986e-03, 5.352e-05, -4.3706e-04, 1.0166e-04, -1.1852e-05, 7.4135e-07, -1.9728e-08),
    14: (0.0, -2.3664e-01, 1.3508e-01, -4.792e-02, 1.1737e-02, -1.9547e-03, 2.151e-04, -1.4904e-05, 5.8727e-07, -1.0009e-08),
    15: (-14.507, -1.1415e-01, 5.608e-02, -1.8655e-02, 4.2292e-03, -6.5227e-04, 6.6352e-05, -4.1944e-06, 1.4766e-07, -2.1964e-09),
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
