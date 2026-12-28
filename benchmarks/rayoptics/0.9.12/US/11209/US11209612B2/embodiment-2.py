"""US11209612B2/embodiment-2: wide-angle lens, 6 elements, 2.934 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.934 / 2.2
HALF_FIELD = 47.725

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (6.006, 0.22, (1.5445, 55.99)),
    (20.233, 0.098, None),
    (-4.738, 0.474, (1.5445, 55.99)),
    (-2.389, 0.03, None),  # 5
    (2.029, 0.323, (1.6613, 20.37)),
    (2.114, 0.389, None),
    (-6.197, 0.48, (1.5352, 56.09)),
    (-1.654, 0.241, None),
    (-0.744, 0.319, (1.6713, 19.24)),  # 10
    (-1.244, 0.119, None),
    (0.934, 0.665, (1.5352, 56.09)),
    (1.022, 1.031, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.42945, -4.4332e-02, 1.2184e-01, -1.8164e-01, -2.3447e-01, 2.5231e-01, 2.9261e-01, 7.9685e-02),
    3: (0.0, 1.0263e-01, 8.4413e-02, -1.1534e-02, -3.7043e-01, -1.1526e-01, 5.89e-02, 2.4656e-02),
    4: (-0.099981, 1.4759e-01, -2.7278e-02, -1.217e-01, -1.3166e-01, -1.7395e-02, -1.2049e-01, -4.4148e-01),
    5: (-0.02109, -1.1219e-01, 1.7532e-01, -4.5372e-01, 4.4403e-01, -1.2696e-01, -4.7381e-01, 4.6229e-01),
    6: (-8.0062, -7.9092e-02, -1.0754e-01, 1.4251e-01, -2.8827e-01, -1.341e-01, 3.6657e-01, -1.5154e-01),
    7: (-4.0441, -6.8885e-02, -1.1356e-01, 2.6943e-02, -1.541e-01, 2.787e-01, -3.7609e-01, 1.9924e-01),
    8: (0.0, -9.1115e-02, 9.0956e-02, 1.3603e-02, -4.593e-02, -2.0649e-02, 4.4145e-02, 1.1078e-02),
    9: (0.88493, -6.4711e-02, 7.6904e-02, 2.0691e-02, -8.7582e-03, 2.4274e-03, -3.0523e-03, 2.8261e-02),
    10: (-4.7356, 5.4436e-03, -1.1889e-02, -1.3737e-02, -3.8189e-03, -1.3106e-03, 6.9109e-03, -8.2636e-03),
    11: (-6.6759, 3.3032e-02, -4.1299e-03, 3.1817e-04, -1.0746e-03, -1.9419e-04, 1.685e-04, 9.2124e-05),
    12: (-3.8737, -5.9165e-02, 3.8376e-03, 2.2853e-04, 1.7395e-05, 2.6874e-06, -1.9029e-07, -1.0304e-07),
    13: (-3.2838, -4.1961e-02, 5.2471e-03, -5.3895e-04, 1.3406e-05, 7.7727e-07, 1.9953e-09, -9.3325e-10),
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
