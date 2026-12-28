"""US12117670B2/example-4: miniature camera lens, 9 elements, 5.74 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.74 / 1.9
HALF_FIELD = 39.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.402, 0.516, (1.5443, 55.9)),  # 1: stop
    (2.378, 0.074, None),
    (2.52, 0.653, (1.5443, 55.9)),
    (63.185, 0.03, None),
    (6.775, 0.25, (1.6707, 19.2)),  # 5
    (3.301, 0.462, None),
    (15.404, 0.415, (1.5443, 55.9)),
    (11.901, 0.027, None),
    (8.599, 0.279, (1.5443, 55.9)),
    (188.778, 0.439, None),  # 10
    (-6.334, 0.25, (1.5443, 55.9)),
    (-7.997, 0.036, None),
    (392.034, 0.668, (1.5443, 55.9)),
    (-11.974, 0.078, None),
    (4.802, 0.537, (1.6707, 19.2)),  # 15
    (4.935, 0.453, None),
    (5.775, 0.844, (1.5443, 55.9)),
    (2.339, 0.35, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.588, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.9012, -7.994e-04, 5.419e-03, -8.271e-03, 6.971e-03, -3.507e-03, 8.499e-04, -8.421e-05),
    2: (-2.147, -2.861e-02, -9.334e-03, -1.345e-04, 1.399e-03, -4.728e-04, 6.082e-04, -1.76e-04),
    3: (0.08904, -4.306e-02, -1.414e-02, 1.832e-03, 2.302e-04, 1.697e-03, -3.328e-04, -3.047e-05),
    4: (0.0, 2.292e-03, -8.723e-03, 6.868e-04, 3.654e-03, -1.973e-03, 3.245e-04, 5.633e-05),
    5: (-12.41, 5.31e-04, 7.789e-03, -7.753e-03, 4.743e-03, -3.698e-03, 1.707e-03, -2.556e-04),
    6: (-2.497, -8.075e-04, 1.502e-02, -6.92e-03, -2.357e-04, 8.834e-04, 1.593e-04, -9.905e-05),
    7: (92.45, -1.7e-02, -1.655e-02, 9.043e-03, -3.338e-03, -1.586e-03, 1.319e-03, -3.019e-04),
    8: (0.0, -5.718e-02, -8.949e-03, -5.915e-04, -5.804e-05, 8.364e-04, -2.487e-04, -1.447e-05),
    9: (0.0, -7.128e-02, 2.415e-03, 1.567e-03, 1.756e-03, -5.386e-04, 8.943e-05, -8.17e-06),
    10: (0.0, -3.951e-02, -1.112e-02, 1.708e-02, -7.62e-03, 1.997e-03, -2.67e-04, 1.648e-05),
    11: (0.0, -4.469e-02, 3.964e-03, -3.076e-04, 1.748e-03, -5.094e-04, 4.697e-05, 5.914e-07),
    12: (0.0, -3.232e-02, -1.41e-02, 1.864e-02, -7.813e-03, 1.776e-03, -2.437e-04, 1.777e-05),
    13: (0.0, 1.437e-02, -1.873e-02, 7.21e-03, -2.245e-03, 4.654e-04, -6.771e-05, 2.21e-06),
    14: (0.0, 2.501e-02, -1.397e-02, 3.755e-04, 1.118e-03, -2.722e-04, 2.208e-05, -4.743e-07),
    15: (0.0, -6.329e-04, -2.159e-02, 8.081e-03, -1.884e-03, 2.842e-04, -2.338e-05, 6.7e-07),
    16: (-0.6897, -9.017e-03, -1.229e-02, 4.416e-03, -8.35e-04, 9.158e-05, -5.301e-06, 1.156e-07),
    17: (-51.88, -4.852e-02, -3.546e-03, 3.675e-03, -6.144e-04, 4.62e-05, -1.623e-06, 2.065e-08),
    18: (-5.901, -3.395e-02, 5.67e-03, -6.476e-04, 5.064e-05, -2.473e-06, 6.487e-08, -6.571e-10),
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
