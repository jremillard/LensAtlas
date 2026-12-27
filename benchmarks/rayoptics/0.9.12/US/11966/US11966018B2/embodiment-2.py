"""US11966018B2/embodiment-2: miniature camera lens, 9 elements, 4.755 mm, f/1.95. RayOptics
0.9.12.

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
EPD = 4.755 / 1.95
HALF_FIELD = 42.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.084, None),  # 1: stop
    (11.683, 0.344, (1.5444, 55.82)),
    (-34.233, 0.03, None),
    (5.536, 0.314, (1.67, 19.39)),
    (5.645, 0.245, None),  # 5
    (192.63, 0.51, (1.5346, 55.69)),
    (-6.258, 0.204, None),
    (-7.001, 0.29, (1.661, 20.53)),
    (17.324, 0.307, None),
    (9.604, 0.613, (1.5444, 55.82)),  # 10
    (-9.458, 0.048, None),
    (17.635, 0.33, (1.661, 20.53)),
    (21.282, 0.873, None),
    (-2.236, 0.981, (1.5346, 55.69)),
    (-1.216, 0.033, None),  # 15
    (2.174, 0.425, (1.5661, 37.71)),
    (1.446, 0.171, None),
    (3.152, 0.65, (1.5444, 55.82)),
    (1.779, 1.1, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.562, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (45.153, 1.9499e-02, -7.8052e-03, -1.7658e-03, 1.3931e-02, -2.3464e-02, 2.1212e-02, -1.0902e-02, 2.9664e-03, -3.2271e-04),
    3: (-99.0, 8.3664e-02, -2.2831e-01, 4.7984e-01, -7.0174e-01, 7.0011e-01, -4.6161e-01, 1.9134e-01, -4.4823e-02, 4.5091e-03),
    4: (14.728, 1.6225e-02, -1.9325e-01, 4.1388e-01, -5.9308e-01, 5.6842e-01, -3.4557e-01, 1.2284e-01, -2.1242e-02, 9.2097e-04),
    5: (-26.584, -1.4288e-02, -5.1302e-03, -3.605e-02, 1.4884e-01, -2.5527e-01, 2.6152e-01, -1.5879e-01, 5.2961e-02, -7.4732e-03),
    6: (-99.0, -2.629e-02, -2.9171e-02, 3.312e-02, -4.0916e-02, 3.7159e-02, -1.6312e-02, 2.9111e-03, 0.0, 0.0),
    7: (9.1205, -3.0764e-02, -3.0541e-02, 3.2996e-02, -3.3521e-02, 2.7106e-02, -1.1743e-02, 1.9653e-03, 0.0, 0.0),
    8: (11.492, -4.7566e-02, 1.3858e-02, -2.1194e-02, 3.4741e-02, -3.8656e-02, 2.7447e-02, -1.1735e-02, 2.4666e-03, -1.5275e-04),
    9: (-98.868, -5.4416e-02, 2.2341e-02, -1.3773e-02, 4.1011e-03, -8.0853e-04, -2.3919e-05, 3.6343e-05, 0.0, 0.0),
    10: (-54.956, -1.7514e-02, 1.3287e-02, -2.3408e-02, 1.9145e-02, -1.0075e-02, 2.7534e-03, -2.8412e-04, 0.0, 0.0),
    11: (20.512, -3.5665e-02, 6.9079e-02, -9.0783e-02, 6.1153e-02, -2.2429e-02, 4.0616e-03, -2.7345e-04, 0.0, 0.0),
    12: (27.315, -6.4214e-02, 4.7056e-02, -6.4369e-02, 3.3433e-02, -4.3402e-03, -2.1668e-03, 8.1206e-04, -7.9626e-05, 5.9754e-07),
    13: (-59.336, -2.9232e-02, 4.3888e-03, -1.6416e-02, 1.1128e-02, -3.4061e-03, 5.2282e-04, -3.1799e-05, -5.7995e-07, 1.0561e-07),
    14: (-5.4477, -2.352e-02, 2.7984e-03, -1.6397e-03, 5.212e-04, -4.2005e-05, 0.0, 0.0, 0.0, 0.0),
    15: (-2.567, -2.6295e-02, -2.0074e-03, 1.7681e-03, -2.8776e-04, 2.3378e-05, 0.0, 0.0, 0.0, 0.0),
    16: (-2.8686, -5.2859e-02, 1.3625e-02, -1.8754e-03, 4.2425e-05, 2.727e-05, -4.6822e-06, 3.5903e-07, -1.3483e-08, 1.9758e-10),
    17: (-5.0468, 6.5092e-02, -4.9769e-02, 1.5666e-02, -2.8387e-03, 3.223e-04, -2.3464e-05, 1.0705e-06, -2.7967e-08, 3.1978e-10),
    18: (-4.588, 1.1141e-01, -6.9607e-02, 1.9901e-02, -3.3742e-03, 3.601e-04, -2.4398e-05, 1.0192e-06, -2.3972e-08, 2.4313e-10),
    19: (-0.87023, -4.3072e-02, 3.2059e-03, 1.7311e-04, -9.0197e-05, 1.1229e-05, -7.2599e-07, 2.6562e-08, -5.2827e-10, 4.5039e-12),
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
