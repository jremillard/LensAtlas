"""US10409034B2/embodiment-3: miniature camera lens, 6 elements, 4.449 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.449 / 2.2
HALF_FIELD = 41.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.715, 0.591, (1.5439, 55.95)),
    (10.367, 0.049, None),
    (6.178, 0.27, (1.6448, 22.44)),
    (2.878, 0.471, None),  # 5
    (-472.983, 0.531, (1.5439, 55.95)),
    (-5.918, 0.232, None),
    (-3.746, 0.413, (1.6355, 23.97)),
    (-10.573, 0.313, None),
    (3.18, 0.442, (1.741, 52.64)),  # 10
    (-116.617, 0.892, None),
    (-1.441, 0.294, (1.713, 53.87)),
    (-5.749, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.142, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30389, 5.865e-03, 5.6878e-04, -1.8042e-02, 3.9165e-03, -4.1161e-03, 6.7343e-03, -1.0287e-02),
    3: (44.281, -1.2423e-01, 1.1177e-01, -3.7383e-02, -4.1406e-02, 3.9467e-03, 7.2832e-03, -1.4124e-03),
    4: (24.467, -1.4087e-01, 1.8551e-01, -6.4125e-02, -3.2558e-02, 4.1102e-03, 1.1943e-02, -7.7114e-04),
    5: (4.9734, -4.3848e-02, 8.8717e-02, -4.1824e-02, 1.2612e-02, -2.2376e-02, 5.3579e-02, -3.1732e-02),
    6: (0.0, -7.2178e-02, -1.6962e-02, -1.3355e-02, -2.0896e-02, 2.8517e-02, -1.9807e-02, 1.5486e-02),
    7: (-37.225, -7.5194e-02, -2.7516e-02, 6.9807e-03, 6.2386e-03, -1.3249e-02, 7.9794e-03, -7.0905e-04),
    8: (-37.774, -1.1437e-01, 7.6572e-02, -1.5052e-02, -4.5779e-04, 2.2207e-03, -1.2949e-03, 1.796e-04),
    9: (-9.4587, -1.1773e-01, 5.8477e-02, -1.0497e-03, -2.068e-03, -3.081e-04, 1.1337e-04, -2.0147e-06),
    10: (-1.2292, -5.8477e-02, 8.6225e-04, -2.9036e-04, -9.19e-04, 5.9285e-04, -1.9204e-04, 2.3038e-05),
    11: (0.0, 2.8401e-02, -3.0672e-02, 8.9526e-03, -1.6183e-03, 1.7778e-04, -1.411e-05, 8.5773e-07),
    12: (-1.5648, 2.352e-02, -1.5564e-02, 5.8204e-03, -9.9131e-04, 8.9466e-05, -4.2384e-06, 8.5849e-08),
    13: (-18.645, 3.804e-03, -8.2471e-03, 2.6979e-03, -5.1284e-04, 5.2829e-05, -2.6883e-06, 6.0305e-08),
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
