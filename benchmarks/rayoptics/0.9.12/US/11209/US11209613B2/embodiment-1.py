"""US11209613B2/embodiment-1: miniature camera lens, 6 elements, 3.224 mm, f/2.21. RayOptics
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
EPD = 3.224 / 2.21
HALF_FIELD = 44.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.075, None),  # 1: stop
    (1.823, 0.22, (1.5445, 55.99)),
    (2.108, 0.03, None),
    (1.922, 0.413, (1.5445, 55.99)),
    (9.402, 0.18, None),  # 5
    (-2.498, 0.233, (1.6613, 20.37)),
    (-2.572, 0.315, None),
    (-3.446, 0.404, (1.5352, 56.09)),
    (-1.965, 0.195, None),
    (-0.773, 0.289, (1.6713, 19.24)),  # 10
    (-1.243, 0.044, None),
    (1.044, 0.876, (1.5352, 56.09)),
    (1.13, 0.987, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.5024, -4.2689e-02, 1.8773e-01, -2.0745e-01, -1.1863e+00, 2.6157e-01, 8.882e+00, -1.1374e+01),
    3: (4.7321, 5.8914e-02, 2.9298e-02, -4.9699e-01, 1.7174e-02, 2.1259e+00, 5.0722e+00, -1.5949e+01),
    4: (-0.33183, 7.5469e-02, 9.8736e-02, -2.943e-01, -9.1687e-02, 1.8067e+00, 3.6024e+00, -1.0544e+01),
    5: (-36.046, -1.1174e-01, -8.911e-02, -3.9316e-01, 3.6211e-01, 4.2205e-01, -1.9515e+00, 4.6734e+00),
    6: (5.5175, -1.4494e-01, -1.2983e-01, -1.4421e-01, -4.9163e-03, 2.7311e-01, 1.0332e+00, 1.1053e+00),
    7: (3.2149, -4.2592e-02, -3.9639e-02, 7.4373e-02, 9.46e-02, -4.5419e-02, -4.361e-02, 2.3127e-01),
    8: (-6.0394, -1.1674e-01, 3.1577e-02, 1.7961e-02, -2.1893e-02, 8.1895e-04, 8.8295e-02, -8.415e-02),
    9: (1.3896, -1.2603e-01, 5.0178e-02, 2.3227e-02, 6.4746e-03, 9.2807e-03, 6.1061e-03, 2.7377e-03),
    10: (-5.9985, -4.3922e-02, -1.1186e-02, 3.7172e-03, -9.5044e-04, -4.7198e-03, -2.2262e-03, -3.9855e-04),
    11: (-5.6126, 4.0254e-02, -1.83e-02, -1.1917e-03, 3.6501e-04, 2.0703e-04, 6.7145e-05, -2.243e-05),
    12: (-7.2013, -7.4116e-02, 1.1153e-02, 1.2392e-04, -4.6627e-05, -5.2451e-06, -2.0382e-06, 3.3257e-07),
    13: (-4.7494, -3.9356e-02, 6.6666e-03, -9.4709e-04, 5.4342e-05, -4.0911e-07, -7.3082e-08, 5.675e-09),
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
