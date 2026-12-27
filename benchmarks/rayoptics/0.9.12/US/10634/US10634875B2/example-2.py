"""US10634875B2/example-2: miniature camera lens, 6 elements, 4.18 mm, f/1.94. RayOptics 0.9.12.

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
EPD = 4.18 / 1.94
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3332, None),  # 1: stop
    (1.7028, 0.6416, (1.5443, 55.86)),
    (6.5246, 0.0465, None),
    (4.27, 0.24, (1.6503, 21.54)),
    (2.5747, 0.4002, None),  # 5
    (9.7482, 0.4336, (1.5348, 55.66)),
    (12.9117, 0.4621, None),
    (-5.303, 0.5312, (1.5443, 55.86)),
    (-1.6788, 0.1, None),
    (2.9212, 0.53, (1.5348, 55.66)),  # 10
    (1.312, 0.385, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.7502, None),
    (-5.651, 0.35, (1.5348, 55.66)),
    (0.0, 0.02, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9455152, 1.487957e-02, 3.284125e-02, -6.34368e-02, 5.954322e-02, -2.471966e-02, -1.335575e-03, 0.0),
    3: (0.0, -2.985415e-01, 7.054312e-01, -9.836895e-01, 8.729789e-01, -5.277462e-01, 1.926073e-01, -3.241995e-02),
    4: (0.0, -3.646561e-01, 8.657295e-01, -1.039339e+00, 7.036872e-01, -2.204561e-01, -2.042024e-03, 1.268775e-02),
    5: (-2.445722, -1.461948e-01, 5.338783e-01, -1.120021e+00, 1.993354e+00, -2.345707e+00, 1.563715e+00, -4.338346e-01),
    6: (0.0, -1.356296e-01, 1.092668e-01, -4.034649e-01, 9.18715e-01, -1.185237e+00, 8.074177e-01, -2.138319e-01),
    7: (0.0, -1.007042e-01, 1.142562e-01, -4.063103e-01, 6.800028e-01, -6.153403e-01, 2.909963e-01, -5.418651e-02),
    8: (1.741289, 9.504462e-02, -8.421107e-02, 3.577367e-02, -1.283805e-02, 3.276015e-03, -2.831856e-04, -3.598647e-05),
    9: (-8.396204, -4.156058e-02, 6.143047e-02, -6.078007e-02, 4.097848e-02, -1.495481e-02, 2.67656e-03, -1.882258e-04),
    10: (0.0, -1.534997e-01, 2.438852e-02, 1.674802e-04, 1.135067e-03, -6.489208e-04, 1.040425e-04, -5.497836e-06),
    11: (-5.144501, -6.746817e-02, 1.961e-02, -4.374128e-03, 6.12539e-04, -5.280327e-05, 2.17753e-06, 1.77545e-11),
    14: (0.0, 1.043931e-02, 2.985015e-03, -9.738338e-04, 1.164532e-04, -6.542061e-06, 1.444622e-07, 0.0),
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
