"""US11740435B2/example-8: miniature camera lens, 9 elements, 5.72 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.72 / 1.9
HALF_FIELD = 39.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.466, 0.533, (1.5443, 55.9)),  # 1: stop
    (2.443, 0.072, None),
    (2.511, 0.619, (1.5443, 55.9)),
    (-189.939, 0.03, None),
    (7.76, 0.25, (1.6707, 19.2)),  # 5
    (3.456, 0.468, None),
    (20.88, 0.365, (1.5443, 55.9)),
    (15.014, 0.056, None),
    (28.658, 0.413, (1.5443, 55.9)),
    (18.703, 0.208, None),  # 10
    (-13.558, 0.307, (1.5443, 55.9)),
    (-6.202, 0.048, None),
    (1021.46, 0.532, (1.5443, 55.9)),
    (-10.655, 0.239, None),
    (5.249, 0.423, (1.6707, 19.2)),  # 15
    (4.713, 0.391, None),
    (4.156, 0.987, (1.5443, 55.9)),
    (2.167, 0.35, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.735, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.8414, -1.407e-04, 5.132e-03, -8.06e-03, 6.846e-03, -3.475e-03, 8.393e-04, -8.387e-05),
    2: (-2.468, -2.931e-02, -8.856e-03, -7.704e-06, 1.252e-03, -3.896e-04, 6.083e-04, -1.857e-04),
    3: (-0.04268, -4.587e-02, -1.374e-02, 2.129e-03, 3.459e-04, 1.76e-03, -3.426e-04, -2.996e-05),
    4: (0.0, 2.253e-03, -8.979e-03, 8.862e-04, 3.663e-03, -2.068e-03, 4.01e-04, 4.918e-05),
    5: (-11.34, 8.668e-04, 6.867e-03, -8.134e-03, 4.785e-03, -3.686e-03, 1.746e-03, -2.766e-04),
    6: (-1.784, -1.22e-03, 1.254e-02, -7.046e-03, 2.514e-05, 7.466e-04, 2.377e-04, -1.359e-04),
    7: (127.7, -1.981e-02, -1.63e-02, 8.683e-03, -3.888e-03, -1.421e-03, 1.382e-03, -2.996e-04),
    8: (0.0, -4.741e-02, -1.291e-02, 1.093e-05, 2.606e-04, 7.518e-04, -1.786e-04, -1.369e-05),
    9: (0.0, -6.336e-02, 2.449e-03, 9.074e-04, 2.122e-03, -4.69e-04, 6.983e-05, -2.573e-05),
    10: (0.0, -4.792e-02, -1.224e-02, 1.666e-02, -7.745e-03, 1.982e-03, -2.552e-04, 1.66e-05),
    11: (0.0, -5.105e-02, 2.813e-03, -4.393e-04, 1.862e-03, -4.666e-04, 5.53e-05, -2.443e-06),
    12: (0.0, -3.398e-02, -1.134e-02, 1.832e-02, -7.726e-03, 1.776e-03, -2.4e-04, 1.815e-05),
    13: (0.0, 1.575e-02, -1.928e-02, 7.931e-03, -2.457e-03, 4.84e-04, -6.294e-05, 2.285e-06),
    14: (0.0, 2.14e-02, -1.295e-02, 3.854e-04, 1.125e-03, -2.791e-04, 2.233e-05, -4.112e-07),
    15: (0.0, 3.612e-03, -2.183e-02, 7.978e-03, -1.855e-03, 2.749e-04, -2.217e-05, 6.678e-07),
    16: (-0.8316, -1.011e-02, -1.222e-02, 4.382e-03, -8.29e-04, 9.128e-05, -5.33e-06, 1.201e-07),
    17: (-22.49, -5.238e-02, -3.107e-03, 3.663e-03, -6.163e-04, 4.657e-05, -1.649e-06, 2.11e-08),
    18: (-5.182, -3.32e-02, 5.539e-03, -6.437e-04, 5.041e-05, -2.448e-06, 6.41e-08, -6.654e-10),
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
