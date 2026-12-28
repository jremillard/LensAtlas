"""US11402613B2/embodiment-2: miniature camera lens, 6 elements, 3.516 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 3.516 / 2.8
HALF_FIELD = 42.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.371, 0.466, (1.5439, 55.95)),
    (3.139, 0.107, None),
    (5.972, 0.54, (1.5439, 55.95)),
    (-11.77, 0.291, None),  # 5
    (-2.624, 0.3, (1.5672, 37.49)),
    (-0.854, 0.055, None),
    (-1.129, 0.281, (1.6713, 19.24)),
    (3.702, 0.151, None),
    (3.858, 0.678, (1.6713, 19.24)),  # 10
    (-3.089, 0.173, None),
    (12.097, 0.517, (1.5843, 28.25)),
    (1.358, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.252, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.66028, -7.5865e-02, 2.2542e-01, -1.3738e+00, 2.0135e+00, -4.6573e-01, 6.0412e-01, -3.1561e+00, 0.0, 0.0),
    3: (0.0, -9.9925e-02, 2.6304e-02, -1.5862e+00, 2.3436e+00, 7.2658e-02, 1.1755e+00, -1.5932e-01, 0.0, 0.0),
    4: (0.0, -9.6191e-02, 6.5569e-02, -1.7785e+00, 2.6442e+00, 1.4779e+00, -6.0193e-01, -9.8474e-02, 0.0, 0.0),
    5: (0.0, -5.79e-02, -2.9526e-01, 7.5229e-01, -1.2837e+00, -4.4174e-01, 2.7688e-01, 2.7999e+00, 0.0, 0.0),
    6: (5.1997, -1.7567e-01, 7.4315e-02, -2.6566e-01, 2.265e-01, -4.3297e-01, -1.6103e+00, -1.0716e+00, 0.0, 0.0),
    7: (-11.973, -2.0682e-01, 5.6213e-02, 2.0435e-02, 2.3463e-02, -2.7589e-01, -1.9683e-01, 3.7555e-01, 0.0, 0.0),
    8: (-23.939, -9.5064e-02, 5.3601e-02, -9.3863e-01, 1.7132e+00, -2.4615e+00, 2.313e+00, -7.8089e-01, 0.0, 0.0),
    9: (0.0, -2.6828e-01, 5.6293e-01, -1.4131e+00, 1.878e+00, -1.4911e+00, 6.2987e-01, -1.0221e-01, 0.0, 0.0),
    10: (0.0, -4.5284e-02, -1.8608e-02, -6.6961e-02, 1.3029e-01, -1.2553e-01, 5.005e-02, -6.7016e-03, 0.0, 0.0),
    11: (-5.6777, 2.4922e-01, -5.4174e-01, 5.3606e-01, -2.8405e-01, 8.2899e-02, -1.2533e-02, 7.6411e-04, 0.0, 0.0),
    12: (17.543, -1.0823e-01, -2.943e-01, 3.7774e-01, -1.7415e-01, 2.3731e-02, 8.9193e-03, -4.1696e-03, 6.4677e-04, -3.6399e-05),
    13: (-2.9488, -2.1706e-01, 8.2548e-02, 2.5533e-02, -4.4412e-02, 2.2628e-02, -6.3073e-03, 1.0241e-03, -9.0833e-05, 3.4034e-06),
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
