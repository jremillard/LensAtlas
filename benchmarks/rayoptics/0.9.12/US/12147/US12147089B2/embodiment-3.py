"""US12147089B2/embodiment-3: miniature camera lens, 7 elements, 4.734 mm, f/1.69. RayOptics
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
EPD = 4.734 / 1.69
HALF_FIELD = 39.875

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.442, None),  # 1: stop
    (2.162, 0.796, (1.5444, 55.82)),
    (11.283, 0.07, None),
    (7.189, 0.25, (1.67, 19.39)),
    (4.378, 0.468, None),  # 5
    (32.362, 0.334, (1.6153, 25.94)),
    (38.436, 0.147, None),
    (29.125, 0.35, (1.67, 19.39)),
    (14.066, 0.196, None),
    (-4.75, 0.574, (1.5444, 55.82)),  # 10
    (-5.178, 0.03, None),
    (1.846, 0.558, (1.5444, 55.82)),
    (4.728, 0.694, None),
    (-7.207, 0.545, (1.5346, 55.69)),
    (3.604, 0.504, None),  # 15
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, 2.8563e-02, -1.5032e-01, 4.1071e-01, -6.8717e-01, 7.2485e-01, -4.8608e-01, 2.008e-01, -4.6701e-02, 4.6797e-03),
    3: (0.0, -7.3564e-02, 6.4845e-02, 6.7513e-03, -1.0367e-01, 1.3869e-01, -1.0091e-01, 4.3616e-02, -1.0456e-02, 1.0764e-03),
    4: (0.0, -8.4876e-02, 3.5607e-02, 1.8768e-01, -4.7184e-01, 5.7283e-01, -4.1513e-01, 1.8235e-01, -4.4454e-02, 4.6493e-03),
    5: (0.0, -2.7053e-02, -8.2514e-02, 5.2903e-01, -1.4059e+00, 2.2444e+00, -2.2794e+00, 1.4466e+00, -5.2394e-01, 8.3337e-02),
    6: (0.0, -5.7436e-02, 1.6309e-01, -7.1606e-01, 1.7682e+00, -2.9036e+00, 3.0799e+00, -2.0354e+00, 7.6498e-01, -1.2462e-01),
    7: (0.0, -4.7511e-02, -7.1539e-02, 5.1882e-01, -1.6485e+00, 2.8256e+00, -2.9255e+00, 1.8069e+00, -6.0902e-01, 8.5853e-02),
    8: (0.0, -1.6312e-01, 3.9972e-01, -1.3179e+00, 2.842e+00, -3.9304e+00, 3.4863e+00, -1.9345e+00, 6.1497e-01, -8.5812e-02),
    9: (0.0, -5.4307e-02, 2.9417e-02, -1.0763e-01, 1.4092e-01, -7.8209e-02, 1.6294e-02, 2.1423e-03, -1.523e-03, 1.8924e-04),
    10: (0.0, 1.0964e-01, -5.4951e-02, -7.44e-02, 1.1281e-01, -5.5493e-02, 8.9062e-03, 1.8584e-03, -8.9086e-04, 9.5554e-05),
    11: (-5.2036, -1.22e-01, 3.5557e-02, 6.6666e-02, -9.5425e-02, 6.1079e-02, -2.1266e-02, 4.0806e-03, -4.016e-04, 1.5607e-05),
    12: (-1.6275, -9.5035e-02, -1.8062e-02, 8.3711e-03, 1.7242e-02, -1.6704e-02, 6.4603e-03, -1.2774e-03, 1.2803e-04, -5.1776e-06),
    13: (0.0, 1.5304e-01, -2.6281e-01, 1.868e-01, -8.1945e-02, 2.3415e-02, -4.323e-03, 4.9208e-04, -3.11e-05, 8.283e-07),
    14: (0.0, -2.6719e-02, -1.6891e-02, -7.3603e-03, 1.4709e-02, -6.2601e-03, 1.2989e-03, -1.4766e-04, 8.868e-06, -2.2117e-07),
    15: (0.0, -6.177e-02, -3.8156e-04, 3.8422e-03, -9.6845e-04, 1.2178e-04, -8.9671e-06, 3.7821e-07, -7.2447e-09, 0.0),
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
