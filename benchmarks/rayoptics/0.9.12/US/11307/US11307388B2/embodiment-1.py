"""US11307388B2/embodiment-1: wide-angle lens, 6 elements, 3.209 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 3.209 / 2.05
HALF_FIELD = 45.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (2.469, 0.39, (1.5445, 55.99)),
    (2.878, 0.031, None),
    (2.066, 0.391, (1.5445, 55.99)),
    (7.209, 0.178, None),  # 5
    (8.415, 0.217, (1.6447, 22.48)),
    (6.762, 0.208, None),
    (-4.932, 0.394, (1.5352, 56.09)),
    (-1.944, 0.185, None),
    (-0.724, 0.309, (1.6713, 19.24)),  # 10
    (-1.089, 0.03, None),
    (1.06, 0.865, (1.5352, 56.09)),
    (1.106, 1.082, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (7.1751, -1.1931e-01, -2.4098e-02, -1.4454e-01, 2.7367e-01, -1.3186e+00, 2.6117e+00, -2.0509e+00),
    3: (-33.714, -2.1811e-01, 2.4598e-01, -3.0871e-01, 1.6113e-01, 7.3156e-01, -1.7092e+00, 9.9377e-01),
    4: (-16.736, -9.7212e-02, 8.7609e-02, -2.7937e-02, -2.7568e-02, -1.7513e-02, -3.0004e-02, -2.1125e-01),
    5: (-72.113, -7.2592e-02, -1.1567e-01, -6.7315e-02, 1.2638e-01, -1.0955e-01, -8.5003e-02, 8.0683e-02),
    6: (61.495, -1.9378e-01, -1.4075e-01, -8.7717e-02, 1.3013e-01, 1.7063e-01, -4.4246e-03, -7.4714e-02),
    7: (-20.484, -6.1314e-02, -1.0668e-01, 1.3419e-04, 7.8954e-02, 3.1045e-02, -6.2437e-02, 3.1964e-02),
    8: (-10.261, -9.2718e-02, 3.671e-02, 5.8528e-03, -4.3202e-02, -2.0464e-02, 7.901e-02, -2.5824e-02),
    9: (1.3578, -1.0229e-01, 7.4541e-02, 2.4158e-02, 4.5105e-03, 8.4416e-03, 5.5275e-03, -8.2588e-04),
    10: (-4.748, 2.997e-02, -2.0214e-02, 1.2898e-02, -1.2573e-03, -7.6608e-03, -1.6813e-03, 1.0785e-03),
    11: (-4.6938, 5.2208e-02, -1.1427e-02, -1.8644e-03, 7.6754e-05, 1.6806e-04, 7.8946e-05, -2.7579e-05),
    12: (-5.5669, -7.0837e-02, 1.0121e-02, 1.4391e-04, -3.9467e-05, -4.3224e-06, -2.1141e-06, 3.1451e-07),
    13: (-4.1734, -4.0414e-02, 7.355e-03, -1.0009e-03, 5.426e-05, 3.1839e-08, -1.1481e-07, 4.6569e-09),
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
