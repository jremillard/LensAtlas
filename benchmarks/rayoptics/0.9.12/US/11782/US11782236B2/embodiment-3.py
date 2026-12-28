"""US11782236B2/embodiment-3: wide-angle lens, 6 elements, 3.462 mm, f/1.74. RayOptics 0.9.12.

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
EPD = 3.462 / 1.74
HALF_FIELD = 48.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.134, None),  # 1: stop
    (-5.898, 0.244, (1.5444, 55.82)),
    (-26.943, 0.709, None),
    (2.413, 0.581, (1.5444, 55.82)),
    (-37.621, 0.445, None),  # 5
    (-12.069, 0.528, (1.5444, 55.82)),
    (-2.962, 0.066, None),
    (-9.02, 0.379, (1.661, 20.53)),
    (8.984, 0.327, None),
    (-5.78, 1.197, (1.5444, 55.23)),  # 10
    (-1.155, 0.311, None),
    (2.566, 0.447, (1.5385, 56.11)),
    (0.827, 0.76, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.395, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-87.466, 9.1613e-02, -1.5564e-02, -4.3606e-03, 9.7653e-03, -6.0939e-03, 1.9503e-03, -2.4619e-04, -1.6502e-05, 4.6034e-06),
    3: (-33.666, 1.7212e-01, -8.3393e-02, 1.5543e-01, -2.8643e-01, 3.9931e-01, -3.5757e-01, 1.9718e-01, -6.0583e-02, 8.0372e-03),
    4: (-1.6853, 2.9163e-02, -3.045e-02, 1.1387e-01, -2.7325e-01, 4.1483e-01, -3.9675e-01, 2.3128e-01, -7.4608e-02, 1.0257e-02),
    5: (99.0, -2.4345e-02, 4.0082e-03, -3.6949e-02, 9.5273e-02, -1.4124e-01, 1.307e-01, -7.432e-02, 2.4345e-02, -3.3656e-03),
    6: (-1.9584, -7.7e-03, -9.9431e-03, -1.5526e-01, 6.0053e-01, -1.1618e+00, 1.2974e+00, -8.5223e-01, 3.0146e-01, -4.3556e-02),
    7: (1.5485, 7.6614e-02, -5.2601e-01, 9.3859e-01, -1.0506e+00, 8.4826e-01, -5.3176e-01, 2.5063e-01, -7.7435e-02, 1.1457e-02),
    8: (26.048, -2.1679e-03, -4.6256e-01, 5.7131e-01, -2.9629e-01, -2.8648e-02, 1.2426e-01, -5.8936e-02, 9.1916e-03, 0.0),
    9: (17.507, -3.3907e-02, -7.1441e-02, 1.5148e-02, 8.5513e-02, -1.0979e-01, 6.4138e-02, -1.7779e-02, 1.5467e-03, 1.2188e-04),
    10: (-22.453, -3.2826e-02, 3.5904e-02, -8.8968e-02, 1.1839e-01, -1.138e-01, 7.4006e-02, -2.8099e-02, 5.5444e-03, -4.3998e-04),
    11: (-3.5907, -1.4656e-01, 2.0415e-01, -2.6228e-01, 2.3284e-01, -1.3643e-01, 5.1137e-02, -1.1543e-02, 1.415e-03, -7.2156e-05),
    12: (-62.788, -1.012e-01, 6.3953e-02, -3.6614e-02, 1.5057e-02, -4.0519e-03, 6.9446e-04, -7.2762e-05, 4.2402e-06, -1.0527e-07),
    13: (-4.4058, -5.627e-02, 2.5831e-02, -9.304e-03, 2.3009e-03, -3.78e-04, 4.0183e-05, -2.6497e-06, 9.8591e-08, -1.5851e-09),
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
