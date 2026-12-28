"""US10795130B2/embodiment-1: miniature camera lens, 6 elements, 4.276 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.276 / 1.9
HALF_FIELD = 39.395

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.299, None),  # 1: stop
    (2.0, 0.431, (1.7087, 70)),
    (3.112, 0.116, None),
    (6.215, 0.497, (1.5894, 70)),
    (38.087, 0.038, None),  # 5
    (7.08, 0.457, (1.793, 29.55)),
    (2.931, 0.207, None),
    (8.018, 0.384, (1.6448, 70)),
    (-11.119, 0.44, None),
    (-3.61, 0.356, (1.5112, 40)),  # 10
    (-7.295, 0.247, None),
    (1.292, 0.789, (1.5371, 40)),
    (1.196, 0.609, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.605, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.13041, -1.1551766e-02, 6.312905e-03, -1.2856115e-02, 1.4516885e-02, -9.712301e-03, 3.974685e-03, -1.077811e-03),
    3: (3.3466, -2.3617452e-02, -4.6996642e-02, 3.9480026e-02, 6.617722e-03, -1.2903405e-02, 3.413544e-03, -1.653825e-03),
    4: (7.3279, 2.1930122e-02, -3.4852294e-02, 6.396505e-03, 4.3588142e-02, -2.4223254e-02, -1.010027e-03, -2.01988e-05),
    5: (-1069.2, -1.6546152e-02, 1.3802686e-02, -1.2661605e-01, 7.4844564e-02, 1.4820738e-02, -1.4801058e-02, 2.13444e-04),
    6: (16.202, -1.0981626e-01, 4.981306e-03, -3.7701143e-02, -3.2440329e-02, 8.6490977e-02, -3.1245398e-02, 2.73105e-04),
    7: (-17.504, -9.325327e-03, 3.506024e-02, -1.3274647e-01, 1.949593e-01, -1.2979639e-01, 3.2856749e-02, 7.25347e-04),
    8: (-63.207, -2.4208796e-02, -5.590425e-03, 6.8145361e-02, -6.1577835e-02, -2.828474e-03, 2.6847947e-02, -1.0299911e-02),
    9: (55.736, -1.707267e-02, -7.4423989e-02, 1.2767397e-01, -9.7311529e-02, 4.166134e-02, -7.301194e-03, -1.60928e-04),
    10: (-53.334, 1.0069146e-01, -2.9434602e-01, 3.9506429e-01, -4.3802289e-01, 3.0501015e-01, -1.1608906e-01, 1.800371e-02),
    11: (10.389, -1.1205699e-01, 2.0815802e-01, -2.6258875e-01, 1.746396e-01, -6.516633e-02, 1.27e-02, -9.79e-04),
    12: (-7.0389, -1.1205699e-01, 2.9244652e-02, -3.473537e-03, 4.14356e-05, 4.62e-05, 2.66e-06, -1.04e-06),
    13: (-4.6847, -1.2739673e-01, 1.7568946e-02, -2.727595e-03, 1.79707e-04, 2.34e-06, -7.32e-07, 1.49e-08),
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
