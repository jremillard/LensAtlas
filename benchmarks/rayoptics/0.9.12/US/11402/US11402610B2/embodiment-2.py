"""US11402610B2/embodiment-2: wide-angle lens, 6 elements, 3.215 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 3.215 / 2.05
HALF_FIELD = 45.34

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.02, None),  # 1: stop
    (5.184, 0.277, (1.5445, 55.99)),
    (8.99, 0.029, None),
    (2.168, 0.548, (1.5445, 55.99)),
    (-9.405, 0.15, None),  # 5
    (-29.473, 0.212, (1.6447, 22.48)),
    (4.831, 0.308, None),
    (-3.207, 0.382, (1.5352, 56.09)),
    (-1.933, 0.111, None),
    (-0.812, 0.3, (1.6713, 19.24)),  # 10
    (-1.162, 0.03, None),
    (1.042, 0.886, (1.5352, 56.09)),
    (1.065, 1.058, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (10.051, -1.5972e-01, -1.3718e-01, 6.3931e-02, 6.8212e-01, -1.6168e+00, 1.0426e+00, 5.2953e-02),
    3: (-145.11, -3.076e-01, 2.2425e-01, -2.089e-01, 9.3338e-03, 6.2184e-01, -1.1835e+00, 7.3616e-01),
    4: (-8.5361, 1.5168e-04, 1.4822e-01, -9.4705e-02, -8.3776e-02, 2.2907e-02, 7.5147e-02, -4.19e-03),
    5: (-113.21, -4.4197e-03, -9.388e-02, -1.8847e-01, 1.8515e-01, 1.0602e-02, 3.1729e-03, 3.3868e-02),
    6: (120.81, -1.4155e-01, -1.4761e-01, -8.0605e-02, 2.241e-01, 2.0057e-01, -3.4321e-02, -1.2445e-01),
    7: (3.8386, -5.1647e-02, -7.1579e-02, 2.2839e-02, 8.1783e-02, 1.7734e-02, -4.5474e-02, 2.2403e-02),
    8: (-4.2458, -1.1244e-01, 3.7265e-02, 1.0008e-02, -4.8236e-02, -2.7535e-02, 7.9014e-02, 3.1803e-03),
    9: (1.5091, -1.0871e-01, 5.7492e-02, 2.5799e-02, 9.5214e-03, 1.2762e-02, 5.973e-03, -2.2955e-03),
    10: (-6.1282, -4.8886e-03, 2.9454e-03, 1.0237e-02, -1.5134e-03, -5.7432e-03, -2.1074e-03, 1.2844e-03),
    11: (-3.5928, 4.7366e-02, -1.5862e-02, -1.7491e-03, 2.5589e-04, 2.1234e-04, 7.3711e-05, -1.0458e-05),
    12: (-7.0278, -7.1923e-02, 1.1043e-02, 1.184e-04, -4.4691e-05, -5.8398e-06, -2.0749e-06, 3.344e-07),
    13: (-4.3445, -3.8573e-02, 6.9696e-03, -9.3511e-04, 5.4698e-05, -4.9822e-07, -1.0144e-07, 4.7025e-09),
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
