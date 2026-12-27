"""US10678020B2/example-6: miniature camera lens, 6 elements, 4.96 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.96 / 2.3
HALF_FIELD = 18.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.503, 0.9151, (1.544, 55.86)),  # 1
    (-4.5546, 0.04, None),
    (-12.6914, 0.3041, (1.661, 20.37)),  # 3: stop
    (4.7341, 0.2239, None),
    (-39.5113, 0.2724, (1.535, 55.66)),  # 5
    (7.6098, 0.601, None),
    (-2.345, 0.2, (1.544, 55.86)),
    (-10.0664, 0.3556, None),
    (20.0471, 0.306, (1.661, 20.37)),
    (-8.2068, 0.2217, None),  # 10
    (-8.0146, 0.3387, (1.661, 20.37)),
    (10.1383, 0.3, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.4252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.270109, 3.234044e-02, 6.090247e-03, -1.740351e-02, 2.209602e-02, -1.992562e-02, 8.725961e-03, -1.116944e-03),
    2: (-0.08213839, -2.663315e-02, 3.393665e-01, -9.136012e-01, 1.406013e+00, -1.265039e+00, 6.19646e-01, -1.273519e-01),
    3: (0.0, 1.247026e-02, 3.539479e-01, -9.228962e-01, 1.279474e+00, -8.696693e-01, 1.798612e-01, 4.331572e-02),
    4: (3.860805, 1.14269e-01, 9.892606e-02, -2.809233e-02, -6.44848e-01, 2.284565e+00, -3.01665e+00, 1.572792e+00),
    5: (0.0, 9.281122e-02, 3.687457e-02, 1.748282e-02, -7.505337e-02, 1.692729e-01, 0.0, 0.0),
    6: (0.0, -4.788385e-02, 1.168039e-02, -9.995571e-02, 1.305287e-02, -3.501296e-02, 0.0, 0.0),
    7: (6.600927, -3.984977e-01, 4.622521e-01, -2.932797e-01, -2.096377e-01, -4.532872e-01, 0.0, 0.0),
    8: (98.99756, -3.705253e-01, 5.22746e-01, -8.194119e-02, -4.891348e-01, 2.951865e-01, 0.0, 0.0),
    9: (0.0, -1.113174e-01, -3.738109e-01, 7.830376e-01, -9.484277e-01, 6.190533e-01, -1.665159e-01, 0.0),
    10: (41.82418, -1.024633e-01, -2.906657e-01, 4.935314e-01, -3.996107e-01, 1.964607e-01, -4.045901e-02, 0.0),
    11: (8.042867, -4.557467e-01, 2.712071e-01, 1.17597e-01, -1.492934e-01, 3.629024e-02, 0.0, 0.0),
    12: (47.05091, -4.393905e-01, 3.635209e-01, -1.711688e-01, 4.450149e-02, -5.913097e-03, 0.0, 0.0),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
