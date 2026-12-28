"""US11237364B2/embodiment-3: miniature camera lens, 6 elements, 3.589 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.589 / 2.4
HALF_FIELD = 41.505

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.176, None),  # 1: stop
    (1.391, 0.344, (1.5439, 55.95)),
    (1.971, 0.059, None),
    (1.616, 0.25, (1.5439, 55.95)),
    (2.088, 0.191, None),  # 5
    (-250.0, 0.402, (1.5439, 55.95)),
    (-1.563, 0.213, None),
    (-1.148, 0.25, (1.6713, 19.24)),
    (-5.678, 0.175, None),
    (-9.488, 0.587, (1.6713, 19.24)),  # 10
    (-2.226, 0.271, None),
    (2.125, 0.531, (1.6397, 23.53)),
    (1.236, 0.198, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.828, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.4144, -9.2917e-02, 5.4935e-02, -4.4668e-01, 3.8897e-01, -3.1287e-01, 2.6673e-01, -8.2431e-01, 0.0, 0.0),
    3: (0.0, -1.9917e-01, 1.0701e-01, -3.0579e-01, -7.4748e-02, -9.4702e-03, -3.8213e-04, -1.0794e-03, 0.0, 0.0),
    4: (0.0, -2.6632e-01, -2.2463e-02, -1.8057e-01, 1.4241e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.4108e-01, -1.2283e-02, -1.1809e+00, 2.2829e+00, -1.4524e+00, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -8.359e-02, -6.2496e-01, 3.5937e+00, -1.5295e+01, 2.854e+01, -1.8799e+01, 0.0, 0.0, 0.0),
    7: (0.58579, 6.0675e-02, -1.7541e-01, 1.5174e+00, -7.6523e+00, 1.4532e+01, -9.1549e+00, 0.0, 0.0, 0.0),
    8: (0.74261, 2.8478e-01, -4.2539e-01, 2.3358e+00, -7.578e+00, 1.0932e+01, -5.3338e+00, 0.0, 0.0, 0.0),
    9: (0.0, 8.6259e-02, -8.5062e-01, 2.1426e+00, -2.9495e+00, 1.7435e+00, -2.0767e-01, -8.5672e-02, 0.0, 0.0),
    10: (0.0, 2.2076e-01, -1.5357e+00, 4.3846e+00, -1.0019e+01, 1.7101e+01, -1.9262e+01, 1.2811e+01, -4.4184e+00, 5.8871e-01),
    11: (0.95872, 1.87e-01, -6.6453e-01, 1.1369e+00, -1.4324e+00, 1.4134e+00, -9.5095e-01, 3.9407e-01, -9.0039e-02, 8.666e-03),
    12: (0.0, -2.8622e-01, -1.2096e-01, 2.1613e-01, -1.1777e-01, 3.4912e-02, -5.8683e-03, 5.1592e-04, -2.0769e-05, 3.5473e-07),
    13: (-1.2531, -3.7845e-01, 2.3228e-01, -1.1306e-01, 3.9874e-02, -9.7181e-03, 1.5508e-03, -1.5225e-04, 8.3743e-06, -2.0057e-07),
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
