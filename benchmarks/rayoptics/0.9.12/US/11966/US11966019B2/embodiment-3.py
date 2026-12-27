"""US11966019B2/embodiment-3: miniature camera lens, 8 elements, 8.131 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.131 / 2.4
HALF_FIELD = 20.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3, None),  # 1: stop
    (2.83, 0.895, (1.5444, 55.82)),
    (-63.606, 0.319, None),
    (6.259, 0.566, (1.661, 20.53)),
    (4.496, 0.22, None),  # 5
    (167.597, 0.411, (1.5444, 55.82)),
    (-9.754, 0.172, None),
    (-4.245, 0.3, (1.64, 23.54)),
    (13.367, 1.405, None),
    (6.065, 0.426, (1.5661, 37.71)),  # 10
    (9.588, 0.771, None),
    (8.719, 0.301, (1.5444, 55.82)),
    (10.603, 0.149, None),
    (27.623, 0.901, (1.661, 20.53)),
    (-9.319, 0.05, None),  # 15
    (3.6, 0.305, (1.5346, 55.69)),
    (1.755, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.813, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.23195, 1.3576e-03, 1.681e-04, -1.9936e-04, 3.6149e-04, -4.251e-04, 2.7458e-04, -1.059e-04, 2.2135e-05, -2.0418e-06),
    3: (-99.0, -1.9387e-04, 2.3867e-03, -1.8085e-03, 9.102e-04, -4.0076e-04, 1.295e-04, -3.3784e-05, 5.9266e-06, -5.5409e-07),
    4: (-25.498, 7.9443e-04, 1.6796e-03, -1.6073e-03, 1.2374e-03, -5.0114e-04, 1.8497e-04, -8.3575e-05, 2.7798e-05, -3.319e-06),
    5: (-14.357, 7.7594e-04, -1.7321e-03, -1.3765e-03, -1.8218e-04, 3.6781e-03, -3.1864e-03, 1.2457e-03, -2.9547e-04, 4.3668e-05),
    6: (-99.0, 1.8689e-03, 1.0832e-03, -6.1125e-03, 6.2897e-03, -7.4597e-04, -1.636e-03, 8.6928e-04, -2.6375e-04, 4.6833e-05),
    7: (29.405, -4.2156e-03, 1.0353e-02, -1.4864e-02, 1.9662e-02, -1.5274e-02, 4.8518e-03, 1.3178e-03, -1.5405e-03, 3.4165e-04),
    8: (0.60691, -4.6319e-03, 1.2406e-02, -2.5437e-02, 3.4795e-02, -3.7013e-02, 2.6542e-02, -1.1036e-02, 2.223e-03, -1.3368e-04),
    9: (80.453, 1.0604e-02, 5.4873e-03, -1.7689e-02, 2.735e-02, -3.3036e-02, 2.7906e-02, -1.4638e-02, 4.2571e-03, -5.2829e-04),
    10: (-43.959, 1.061e-02, -1.9203e-02, 1.3223e-02, -5.9067e-03, 6.7099e-05, 1.2888e-03, -6.6169e-04, 1.4792e-04, -1.2591e-05),
    11: (-53.609, -7.3889e-03, -1.5638e-02, 1.2926e-02, -5.4191e-03, 1.0269e-04, 8.5277e-04, -3.7015e-04, 6.9318e-05, -4.8839e-06),
    12: (-94.734, 5.2037e-02, -7.4285e-02, 3.4592e-02, -1.1709e-02, 3.912e-03, -1.451e-03, 3.9519e-04, -5.8146e-05, 3.4435e-06),
    13: (-99.0, 8.7024e-02, -9.5883e-02, 4.3158e-02, -9.5101e-03, -2.115e-04, 6.4157e-04, -1.5064e-04, 1.5276e-05, -5.9294e-07),
    14: (98.355, 2.9618e-02, -3.8939e-02, 2.5516e-02, -1.0419e-02, 2.597e-03, -3.756e-04, 2.6287e-05, -2.7223e-07, -4.0413e-08),
    15: (-8.2131, 2.8184e-02, -4.4917e-02, 3.3404e-02, -1.5293e-02, 4.449e-03, -8.2595e-04, 9.4646e-05, -6.1063e-06, 1.7017e-07),
    16: (-30.819, -7.766e-02, 1.7285e-02, 4.9287e-03, -4.2307e-03, 1.1807e-03, -1.7264e-04, 1.4011e-05, -5.9111e-07, 9.9311e-09),
    17: (-8.0272, -7.0824e-02, 3.2755e-02, -1.137e-02, 3.1637e-03, -6.8538e-04, 1.0456e-04, -1.0109e-05, 5.4593e-07, -1.2455e-08),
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
