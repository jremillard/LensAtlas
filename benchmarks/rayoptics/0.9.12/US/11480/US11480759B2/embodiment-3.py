"""US11480759B2/embodiment-3: miniature camera lens, 5 elements, 3.165 mm, f/2.23. RayOptics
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
EPD = 3.165 / 2.23
HALF_FIELD = 38.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.27, None),  # 1: stop
    (0.973, 0.492, (1.5369, 55.69)),
    (3.281, 0.035, None),
    (14.779, 0.199, (1.6782, 19.39)),
    (5.051, 0.319, None),  # 5
    (-6.201, 0.243, (1.6782, 19.39)),
    (-15.023, 0.283, None),
    (-7.397, 0.576, (1.5467, 55.82)),
    (-0.881, 0.165, None),
    (-1.124, 0.349, (1.5461, 56.03)),  # 10
    (2.457, 0.257, None),
    (0.0, 0.21, (1.5168, 64.16)),
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.031754, -3.9942e-03, 1.6686e-01, -1.4474e+00, 4.6069e+00, -7.4848e+00, 7.3928e+00, -8.7584e+00, 6.8209e-01, 4.3653e+00),
    3: (-29.832, -9.035e-02, -8.7449e-01, 4.9884e+00, -1.4608e+01, 3.3934e+01, -4.4884e+01, 2.0542e-01, -4.0877e+01, 1.4806e+02),
    4: (413.66, -1.5932e-01, 3.5409e-01, 6.2595e-01, 1.243e+00, 1.8197e+00, -1.0773e+01, -1.7696e+01, -3.9542e+01, 1.7122e+02),
    5: (36.784, -6.4675e-02, 2.9673e+00, -2.0415e+01, 1.1029e+02, -3.4678e+02, 5.8039e+02, -3.4613e+02, -7.1958e+01, -2.5883e+00),
    6: (42.973, -4.8483e-01, 1.271e+00, -1.085e+01, 5.9374e+01, -1.8459e+02, 3.0883e+02, -2.2317e+02, 2.5909e+01, -7.13e+01),
    7: (201.63, -3.6264e-01, 3.8105e-02, 9.6342e-01, -3.532e+00, 8.9072e+00, -9.8053e+00, 3.1693e+00, -2.1149e-01, 8.9697e-01),
    8: (23.239, -1.918e-01, 6.9721e-02, -4.6371e-01, 7.7323e-01, -4.7453e-01, 1.4318e-01, -2.2111e-02, -1.0961e-03, 9.7193e-04),
    9: (-1.1164, 4.1973e-01, -5.9694e-01, 6.6719e-01, -4.9299e-01, 2.0911e-01, -4.6958e-02, 4.703e-03, -1.6532e-04, 7.2406e-05),
    10: (-5.148, -6.5753e-02, 7.0946e-02, -2.212e-02, 4.0737e-03, -9.8586e-04, 2.6617e-04, -3.28e-05, -1.2377e-06, 2.1382e-07),
    11: (-33.266, -1.1652e-01, 8.3629e-02, -5.4745e-02, 2.1228e-02, -4.7694e-03, 6.4139e-04, -4.4901e-05, 2.9868e-07, 6.2145e-08),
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
