"""US12158562B2/example-7: miniature camera lens, 7 elements, 6.66 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.66 / 1.88
HALF_FIELD = 42.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.8949, 0.6124, (1.535, 55.69)),  # 1
    (4.8993, 0.1269, None),
    (0.0, 0.0636, None),  # 3: stop
    (4.9255, 0.6377, (1.535, 55.69)),
    (-39.0374, 0.03, None),  # 5
    (16.819, 0.3, (1.661, 20.37)),
    (5.176, 0.5431, None),
    (108.0257, 0.4164, (1.535, 55.69)),
    (-22.0719, 0.5451, None),
    (-7.1813, 0.4185, (1.661, 20.37)),  # 10
    (32.6862, 0.1598, None),
    (3.0761, 1.088, (1.614, 25.59)),
    (8.4739, 0.6267, None),
    (3.6857, 0.8058, (1.535, 55.69)),
    (2.0578, 0.5, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.9548, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.34726, 4.444418e-03, -5.982046e-03, 6.058122e-03, -8.078666e-03, 5.870959e-03, -2.698971e-03, 7.590894e-04, -1.161684e-04, 7.334119e-06),
    2: (-43.98985, 2.560158e-02, -4.700216e-02, 4.010051e-02, -3.277616e-02, 2.089694e-02, -8.793101e-03, 2.274147e-03, -3.277791e-04, 2.010426e-05),
    4: (-77.96427, 6.600069e-02, -9.871423e-02, 1.043083e-01, -8.519527e-02, 5.118732e-02, -2.033725e-02, 4.973456e-03, -6.760962e-04, 3.871443e-05),
    5: (0.0, 1.579992e-02, -4.208921e-02, 4.942276e-02, -4.65884e-02, 3.552686e-02, -1.897986e-02, 6.268026e-03, -1.131274e-03, 8.484905e-05),
    6: (0.0, 1.048679e-02, -3.781302e-02, 5.354472e-02, -5.443023e-02, 4.180164e-02, -2.240647e-02, 7.591435e-03, -1.4286e-03, 1.130279e-04),
    7: (-2.417374, -8.249169e-04, 4.482846e-04, 7.41509e-04, 1.723197e-03, -2.053331e-03, 9.76831e-04, -1.62427e-04, -6.626032e-06, 3.709809e-06),
    8: (0.0, -1.577602e-02, -6.562991e-03, 1.113895e-02, -2.07149e-02, 2.166603e-02, -1.327918e-02, 4.809152e-03, -9.368994e-04, 7.481025e-05),
    9: (0.0, -1.324454e-02, 7.539471e-04, -3.544776e-03, -7.401439e-04, 2.843907e-03, -1.927935e-03, 6.805502e-04, -1.216312e-04, 8.353475e-06),
    10: (5.124237, -1.45673e-02, 1.832459e-02, -1.065816e-02, 3.01731e-03, -7.752833e-04, 2.926843e-04, -7.601869e-05, 9.666478e-06, -4.760567e-07),
    11: (0.0, -8.763366e-02, 5.355438e-02, -2.636434e-02, 9.600648e-03, -2.673481e-03, 5.53025e-04, -7.523915e-05, 5.743029e-06, -1.830642e-07),
    12: (-4.609278, -4.913096e-02, 2.529297e-02, -1.298567e-02, 4.515585e-03, -1.109081e-03, 1.8946e-04, -2.12463e-05, 1.386057e-06, -3.919165e-08),
    13: (3.60399, 5.697105e-03, -4.496272e-03, 4.114819e-04, 5.461433e-05, -2.070136e-05, 2.771786e-06, -2.019953e-07, 7.931983e-09, -1.313233e-10),
    14: (-6.628468, -7.035171e-02, 2.059902e-02, -4.863038e-03, 7.742467e-04, -7.770699e-05, 4.889883e-06, -1.880928e-07, 4.053395e-09, -3.754828e-11),
    15: (-5.37144, -3.438487e-02, 7.830698e-03, -1.384156e-03, 1.559512e-04, -1.121613e-05, 5.261239e-07, -1.580842e-08, 2.776464e-10, -2.162087e-12),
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
