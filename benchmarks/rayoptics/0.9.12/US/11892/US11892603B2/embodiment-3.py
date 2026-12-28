"""US11892603B2/embodiment-3: miniature camera lens, 8 elements, 7.561 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 7.561 / 2.4
HALF_FIELD = 21.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.382, None),  # 1: stop
    (3.152, 0.495, (1.5346, 55.69)),
    (12.984, 0.125, None),
    (3.764, 0.21, (1.6359, 23.82)),
    (3.079, 0.301, None),  # 5
    (3.854, 0.734, (1.5346, 55.69)),
    (21.704, 0.49, None),
    (-5.19, 0.233, (1.6359, 23.82)),
    (14.233, 0.324, None),
    (3.536, 0.401, (1.5346, 55.69)),  # 10
    (8.39, 1.18, None),
    (-9.747, 0.431, (1.6449, 22.54)),
    (-7.991, 0.399, None),
    (-8.937, 0.771, (1.6701, 19.39)),
    (-4.336, 0.037, None),  # 15
    (-48.072, 0.505, (1.5346, 55.69)),
    (2.61, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.777, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.40221, -3.227e-03, -1.8007e-04, 2.7252e-04, -1.6604e-04, -2.4724e-04, 4.0945e-04, -2.228e-04, 5.6776e-05, -5.7892e-06),
    3: (53.081, -7.1222e-03, 1.1768e-02, -1.2348e-02, 7.8771e-03, -3.2367e-03, 1.0435e-03, -3.189e-04, 7.6492e-05, -9.0035e-06),
    4: (-0.82969, -5.9694e-03, 1.4948e-02, -1.3074e-02, 4.7346e-03, 1.6027e-03, -2.3922e-03, 1.0138e-03, -1.9954e-04, 1.5108e-05),
    5: (-1.0018, -3.1419e-03, 4.4941e-03, -1.8579e-03, -2.823e-03, 5.178e-03, -3.7868e-03, 1.4442e-03, -2.8879e-04, 2.3729e-05),
    6: (1.5071, -2.1137e-04, -1.3594e-03, 3.2956e-03, -8.4724e-04, -2.3387e-04, 3.0742e-04, -1.2365e-04, 2.3482e-05, -1.6537e-06),
    7: (-99.0, -1.7081e-02, -3.7745e-03, 7.206e-03, -3.9788e-03, 1.3486e-03, -8.9079e-05, -8.8259e-05, 2.7818e-05, -2.8846e-06),
    8: (0.33041, -1.0995e-02, -6.7625e-03, 3.2872e-02, -4.2609e-02, 3.3797e-02, -1.7034e-02, 5.3267e-03, -9.5427e-04, 7.4858e-05),
    9: (74.468, -1.3138e-02, -2.3992e-03, 3.2748e-02, -4.5647e-02, 3.7066e-02, -1.8513e-02, 5.686e-03, -9.8824e-04, 7.2128e-05),
    10: (-9.6939, -2.1256e-03, -1.12e-02, 1.0138e-02, -7.0282e-03, 2.1597e-03, 9.4173e-04, -7.2387e-04, 1.5445e-04, -1.0677e-05),
    11: (-69.469, 4.8857e-03, -1.1725e-02, 6.1285e-03, -1.8158e-03, -1.0736e-03, 1.7364e-03, -7.3122e-04, 1.2901e-04, -7.6809e-06),
    12: (23.621, -2.782e-02, -2.1948e-02, 1.8866e-02, -1.5896e-02, 9.7362e-03, -4.3856e-03, 1.3361e-03, -2.3953e-04, 1.8596e-05),
    13: (13.283, -1.4286e-02, -3.9587e-02, 3.128e-02, -1.6297e-02, 6.2335e-03, -1.8349e-03, 4.1595e-04, -6.5134e-05, 5.1827e-06),
    14: (17.605, 2.14e-02, -5.6338e-02, 3.3138e-02, -1.3246e-02, 4.6431e-03, -1.6238e-03, 4.5065e-04, -7.6344e-05, 5.6583e-06),
    15: (1.9571, 2.575e-02, -5.3883e-02, 4.0242e-02, -1.8538e-02, 5.485e-03, -1.0554e-03, 1.3046e-04, -9.8502e-06, 3.6161e-07),
    16: (226.77, -1.2524e-01, 5.2544e-02, -4.7103e-03, -6.0949e-03, 3.266e-03, -7.8316e-04, 1.0143e-04, -6.8244e-06, 1.8523e-07),
    17: (-13.702, -7.243e-02, 4.6945e-02, -2.0872e-02, 6.2996e-03, -1.3013e-03, 1.8058e-04, -1.6066e-05, 8.255e-07, -1.8579e-08),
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
