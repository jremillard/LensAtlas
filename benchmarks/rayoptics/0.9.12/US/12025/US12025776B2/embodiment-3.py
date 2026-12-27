"""US12025776B2/embodiment-3: miniature camera lens, 5 elements, 3.612 mm, f/2.05. RayOptics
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
EPD = 3.612 / 2.05
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.298, None),  # 1: stop
    (1.314, 0.576, (1.5439, 55.95)),
    (4.43, 0.099, None),
    (67.896, 0.242, (1.6504, 21.51)),
    (5.778, 0.401, None),  # 5
    (2.779, 0.3, (1.6504, 21.51)),
    (2.452, 0.311, None),
    (-16.258, 0.769, (1.5439, 55.95)),
    (-1.133, 0.183, None),
    (-7.184, 0.368, (1.5348, 56)),  # 10
    (1.204, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.289, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.27389, -2.2167e-02, 5.0543e-02, -3.626e-01, 1.1011e+00, -1.9679e+00, 1.8203e+00, -7.3375e-01),
    3: (-81.223, -1.1001e-02, -9.4751e-02, -8.1583e-02, 1.3064e+00, -3.3497e+00, 3.4153e+00, -1.305e+00),
    4: (-99.0, -1.5406e-01, 2.7382e-01, -1.4778e-01, 9.7069e-01, -3.1923e+00, 3.8684e+00, -1.6168e+00),
    5: (27.295, -1.0155e-01, 6.3679e-01, -2.2061e+00, 7.9328e+00, -1.6168e+01, 1.669e+01, -6.6377e+00),
    6: (5.7381, -3.6906e-01, 6.477e-01, -2.2161e+00, 4.797e+00, -6.4845e+00, 4.8353e+00, -1.534e+00),
    7: (2.5581, -3.0773e-01, 3.8169e-01, -7.9511e-01, 1.026e+00, -8.6555e-01, 4.2909e-01, -9.0822e-02),
    8: (2.7052, -1.572e-03, -1.3675e-01, 3.8946e-01, -5.1009e-01, 3.1623e-01, -9.0846e-02, 9.7034e-03),
    9: (-4.6914, -2.9719e-02, -1.239e-01, 2.665e-01, -1.7824e-01, 5.64e-02, -8.6731e-03, 5.1786e-04),
    10: (3.9426, -2.3561e-01, 1.1843e-01, 5.6695e-03, -1.8651e-02, 5.7133e-03, -7.3017e-04, 3.4672e-05),
    11: (-9.1047, -1.4372e-01, 9.0735e-02, -4.5574e-02, 1.5544e-02, -3.3502e-03, 3.9721e-04, -1.9285e-05),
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
