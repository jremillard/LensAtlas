"""US11460673B2/embodiment-3: miniature camera lens, 7 elements, 4.25 mm, f/1.66. RayOptics 0.9.12.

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
EPD = 4.25 / 1.66
HALF_FIELD = 38.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.287, None),  # 1: stop
    (2.206, 0.59, (1.5441, 55.93)),
    (-61.135, 0.03, None),
    (-90.458, 0.267, (1.5661, 37.71)),
    (5.787, 0.091, None),  # 5
    (2.131, 0.228, (1.6713, 19.24)),
    (1.768, 0.317, None),
    (5.027, 0.855, (1.5441, 55.93)),
    (-15.22, 0.175, None),
    (-1.916, 0.27, (1.6713, 19.24)),  # 10
    (-2.873, 0.088, None),
    (1.935, 0.468, (1.5441, 55.93)),
    (4.437, 0.727, None),
    (6.065, 0.492, (1.5441, 55.93)),
    (1.679, 0.4, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.193, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.55506, -1.2318e-02, -1.0627e-02, 7.468e-03, -1.4161e-02, 8.111e-03, -1.3087e-03, 0.0, 0.0, 0.0),
    3: (-50.0, -5.0563e-02, 7.8477e-02, -9.0294e-02, 6.8375e-02, -2.8446e-02, 5.1465e-03, 0.0, 0.0, 0.0),
    4: (10.0, 7.3346e-02, -3.5607e-02, 1.919e-02, 1.2535e-03, -4.1814e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-10.0, 8.1886e-02, -6.3808e-02, -4.2818e-02, 3.7229e-02, -7.7251e-03, 0.0, 0.0, 0.0, 0.0),
    6: (-9.0003, -5.4885e-02, 6.9728e-02, -1.7081e-01, 1.3362e-01, -3.6009e-02, 2.7168e-03, 0.0, 0.0, 0.0),
    7: (-0.098416, -1.7481e-01, 1.3891e-01, -1.053e-01, -7.1672e-02, 2.6449e-01, -2.4453e-01, 1.0408e-01, -1.7578e-02, 1.4529e-04),
    8: (0.20046, -2.849e-02, 1.9204e-02, 1.6445e-02, -2.0156e-01, 4.7232e-01, -5.8931e-01, 4.1672e-01, -1.5831e-01, 2.5216e-02),
    9: (-33.644, -7.7852e-02, 1.4474e-01, -2.9633e-01, 3.4034e-01, -2.549e-01, 1.3825e-01, -5.3425e-02, 1.246e-02, -1.2498e-03),
    10: (-1.6306, 2.1441e-02, 1.4807e-01, -4.6694e-01, 6.4493e-01, -4.8487e-01, 2.2114e-01, -6.2663e-02, 1.0356e-02, -7.737e-04),
    11: (-7.702, -1.3788e-01, 3.8596e-01, -7.8996e-01, 1.0003e+00, -7.7097e-01, 3.6977e-01, -1.0794e-01, 1.7546e-02, -1.2179e-03),
    12: (-0.20093, -2.259e-01, 3.8442e-01, -6.9011e-01, 7.691e-01, -5.5538e-01, 2.5843e-01, -7.4619e-02, 1.2103e-02, -8.3687e-04),
    13: (-5.4735, -3.2767e-02, 7.1939e-02, -1.653e-01, 1.579e-01, -8.8645e-02, 3.0443e-02, -6.1679e-03, 6.7282e-04, -3.0419e-05),
    14: (1.3701, -2.7109e-01, 1.2862e-01, -3.9235e-02, -1.5174e-02, 1.8589e-02, -6.6418e-03, 1.159e-03, -1.0122e-04, 3.5509e-06),
    15: (-0.72455, -2.7507e-01, 1.6441e-01, -8.0354e-02, 2.5633e-02, -5.1127e-03, 6.2455e-04, -4.4551e-05, 1.6288e-06, -2.0663e-08),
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
