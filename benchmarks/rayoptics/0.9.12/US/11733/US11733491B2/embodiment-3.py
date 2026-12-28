"""US11733491B2/embodiment-3: wide-angle lens, 6 elements, 2.611 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 2.611 / 2.4
HALF_FIELD = 50.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.276, None),  # 1: stop
    (5.894, 0.216, (1.6701, 19.39)),
    (16.869, 0.103, None),
    (-16.624, 0.382, (1.5661, 37.71)),
    (-1.534, 0.038, None),  # 5
    (-9385.112, 0.2, (1.6701, 19.39)),
    (2.426, 0.195, None),
    (9.15, 0.458, (1.5444, 55.82)),
    (9.083, 0.393, None),
    (-2.476, 0.63, (1.5346, 55.69)),  # 10
    (-0.655, 0.03, None),
    (2.235, 0.474, (1.6701, 19.39)),
    (0.757, 0.7, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.503, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-28.771, -1.2176e-02, 4.077e-01, -5.5724e+00, 4.8006e+01, -2.5689e+02, 8.6618e+02, -1.782e+03, 2.0491e+03, -1.0076e+03),
    3: (8.3646, 1.1629e-02, -5.8036e-01, 1.3675e+01, -1.6791e+02, 1.2927e+03, -6.2131e+03, 1.8288e+04, -3.0122e+04, 2.1474e+04),
    4: (-99.0, -1.5139e-01, -3.3579e-01, 2.6983e+00, -1.6534e+01, -1.3352e+01, 7.4571e+02, -3.9952e+03, 9.1625e+03, -7.7974e+03),
    5: (0.19937, 2.4999e-01, -4.3194e+00, 2.871e+01, -1.4604e+02, 5.3595e+02, -1.3705e+03, 2.3255e+03, -2.3712e+03, 1.1207e+03),
    6: (-98.983, 2.2093e-01, -3.6324e+00, 2.137e+01, -9.1463e+01, 2.711e+02, -5.335e+02, 6.6031e+02, -4.6417e+02, 1.4198e+02),
    7: (-63.606, 3.9814e-01, -2.3379e+00, 9.2025e+00, -2.7818e+01, 5.9705e+01, -8.6533e+01, 7.9882e+01, -4.2064e+01, 9.5456e+00),
    8: (3.8094, -3.063e-01, 8.5633e-01, -3.9154e+00, 1.1924e+01, -2.2654e+01, 2.5642e+01, -1.5553e+01, 4.008e+00, -1.2302e-01),
    9: (-99.0, -3.3812e-01, 1.2134e+00, -4.3005e+00, 9.9938e+00, -1.5762e+01, 1.6483e+01, -1.1e+01, 4.2372e+00, -7.1058e-01),
    10: (-0.77929, -4.3583e-01, 1.5465e+00, -2.7224e+00, 2.0439e+00, 8.6377e-01, -3.1157e+00, 2.6514e+00, -1.0374e+00, 1.6068e-01),
    11: (-3.3121, -4.1326e-01, 7.4781e-01, -1.1958e+00, 1.5808e+00, -1.8951e+00, 1.8015e+00, -1.0684e+00, 3.3547e-01, -4.2415e-02),
    12: (0.17791, 6.1176e-02, -1.6316e-01, -1.3653e-02, 1.5016e-01, -1.3152e-01, 5.755e-02, -1.4198e-02, 1.8823e-03, -1.0446e-04),
    13: (-4.9686, 9.8714e-02, -2.0876e-01, 1.6436e-01, -7.6168e-02, 2.2286e-02, -4.1603e-03, 4.8009e-04, -3.1194e-05, 8.729e-07),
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
