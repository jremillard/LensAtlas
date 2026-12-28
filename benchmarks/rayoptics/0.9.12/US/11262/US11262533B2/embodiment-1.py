"""US11262533B2/embodiment-1: miniature camera lens, 6 elements, 3.81 mm, f/1.69. RayOptics 0.9.12.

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
EPD = 3.81 / 1.69
HALF_FIELD = 38.015

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.437, None),  # 1: stop
    (1.633, 0.595, (1.5467, 55.82)),
    (3.814, 0.146, None),
    (4.962, 0.23, (1.6686, 20.53)),
    (3.433, 0.26, None),  # 5
    (7.033, 0.468, (1.5467, 55.82)),
    (-11.728, 0.221, None),
    (-7.983, 0.457, (1.6422, 23.83)),
    (-59.355, 0.237, None),
    (8.024, 0.662, (1.5467, 55.82)),  # 10
    (-1.305, 0.234, None),
    (-2.56, 0.3, (1.5375, 56.12)),
    (1.394, 0.47, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.383, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.16109, 9.0785e-03, -2.6213e-02, 1.6533e-01, -5.1316e-01, 9.6023e-01, -1.1009e+00, 7.5678e-01, -2.8618e-01, 4.5311e-02),
    3: (-1.6964, -4.1922e-02, 3.2356e-02, -1.5974e-01, 4.8396e-01, -9.4016e-01, 1.1421e+00, -8.3818e-01, 3.3713e-01, -5.6445e-02),
    4: (8.1057, -1.3436e-01, 6.0235e-02, -7.5668e-02, 1.9904e-01, -2.1664e-01, 3.4297e-02, 1.5755e-01, -1.4993e-01, 4.5033e-02),
    5: (5.8076, -1.1122e-01, -4.4786e-03, 4.2854e-01, -1.9684e+00, 5.5086e+00, -9.3617e+00, 9.5093e+00, -5.319e+00, 1.2655e+00),
    6: (-53.301, -4.6844e-02, -1.1637e-01, 3.8469e-01, -1.8445e+00, 5.1217e+00, -8.8361e+00, 9.071e+00, -5.0714e+00, 1.1836e+00),
    7: (96.505, -9.0624e-02, -1.1934e-01, 2.131e-01, -6.2933e-01, 1.0786e+00, -1.049e+00, 6.0764e-01, -1.9865e-01, 2.6281e-02),
    8: (24.095, -1.3385e-01, 6.139e-02, -4.8696e-01, 1.7351e+00, -3.751e+00, 5.0643e+00, -3.9717e+00, 1.6512e+00, -2.8338e-01),
    9: (-75.089, -1.3112e-01, 2.9048e-02, -5.0956e-03, 4.2401e-02, -7.9338e-02, 8.6936e-02, -5.1193e-02, 1.4924e-02, -1.7043e-03),
    10: (23.39, -6.2997e-02, 3.1122e-02, -1.7644e-01, 3.7166e-01, -4.2174e-01, 2.8809e-01, -1.2189e-01, 2.9159e-02, -2.9571e-03),
    11: (-8.3039, -9.9582e-02, 2.0943e-01, -4.0064e-01, 4.7645e-01, -3.2196e-01, 1.2474e-01, -2.7502e-02, 3.205e-03, -1.529e-04),
    12: (-4.0692, -1.1595e-01, -7.4203e-02, 1.6303e-01, -1.069e-01, 3.9462e-02, -8.9766e-03, 1.2432e-03, -9.5987e-05, 3.1619e-06),
    13: (-8.3324, -1.4771e-01, 1.1866e-01, -7.1682e-02, 3.1684e-02, -1.0035e-02, 2.1664e-03, -2.9837e-04, 2.341e-05, -7.9039e-07),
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
