"""US12455434B2/example-6: miniature camera lens, 8 elements, 7.425 mm, f/2.19. RayOptics 0.9.12.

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
EPD = 7.425 / 2.19
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.25, None),  # 1: stop
    (2.561, 0.654, (1.544, 56.44)),
    (7.226, 0.074, None),
    (3.896, 0.295, (1.671, 19.24)),
    (2.784, 0.103, None),  # 5
    (5.506, 0.659, (1.544, 56.44)),
    (25.599, 0.651, None),
    (-101.878, 0.279, (1.544, 56.44)),
    (40.246, 0.387, None),
    (-13.81, 0.521, (1.671, 19.24)),  # 10
    (-12.346, 0.44, None),
    (-7.225, 0.35, (1.535, 55.69)),
    (-24.223, 0.038, None),
    (7.743, 0.536, (1.535, 55.69)),
    (6.525, 0.219, None),  # 15
    (2.571, 0.792, (1.535, 55.69)),
    (2.107, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.7936548, 2.683048e-03, 4.772636e-03, -1.077932e-04, -6.515038e-03, 8.255614e-03, -4.949263e-03, 1.612438e-03, -2.738119e-04, 1.860264e-05),
    3: (0.0, -2.241622e-02, 4.616475e-02, -3.557404e-02, 8.881206e-03, 8.250355e-03, -8.513377e-03, 3.501667e-03, -7.277389e-04, 6.189887e-05),
    4: (-1.164294, -4.533981e-02, 5.211952e-02, -4.239044e-02, 1.405347e-02, 6.571925e-03, -8.382752e-03, 3.498618e-03, -7.032876e-04, 5.671023e-05),
    5: (-3.494259, -5.012628e-03, 1.596016e-02, -3.361908e-02, 5.840876e-02, -6.362194e-02, 4.274691e-02, -1.699053e-02, 3.633041e-03, -3.21928e-04),
    6: (0.0, 2.1825e-02, -1.639283e-02, 3.06964e-02, -2.185321e-02, 3.288918e-03, 6.562625e-03, -4.804096e-03, 1.311665e-03, -1.291016e-04),
    7: (0.0, -4.277061e-03, 2.872402e-02, -5.750362e-02, 7.218803e-02, -5.143127e-02, 1.908589e-02, -2.151859e-03, -6.573147e-04, 1.637549e-04),
    8: (0.0, -4.428547e-02, 2.351907e-03, -1.191259e-02, 1.446723e-02, -9.452379e-03, 1.141127e-03, 2.093199e-03, -1.168624e-03, 1.913841e-04),
    9: (0.0, -5.276128e-02, 1.170745e-02, -8.354675e-03, -6.795268e-03, 1.900136e-02, -1.667581e-02, 7.498855e-03, -1.742301e-03, 1.674958e-04),
    10: (-364.5631, -7.093402e-02, 4.157516e-02, -1.874316e-02, -9.993748e-04, 7.012824e-03, -4.000665e-03, 1.007465e-03, -1.033613e-04, 7.641013e-07),
    11: (-315.9826, -6.938724e-02, 4.961166e-02, -2.654795e-02, 4.942628e-03, 3.374426e-03, -2.486717e-03, 6.955847e-04, -9.304242e-05, 4.909429e-06),
    12: (-8.339333, 2.469742e-02, 7.02293e-04, -1.356951e-02, 7.935928e-03, -2.660061e-03, 5.717765e-04, -8.086573e-05, 6.718821e-06, -2.790282e-07),
    13: (-36.01929, 8.608807e-04, 1.599218e-02, -1.001951e-02, 2.418129e-03, -2.284023e-04, -1.64429e-05, 6.109554e-06, -5.528661e-07, 1.755462e-08),
    14: (0.5432032, -2.374051e-02, 1.012759e-02, -6.597942e-03, 2.218897e-03, -4.584821e-04, 5.899349e-05, -4.48754e-06, 1.835354e-07, -3.154324e-09),
    15: (0.152545, -2.629906e-03, -2.080741e-03, -1.540866e-03, 7.343338e-04, -1.543681e-04, 1.81368e-05, -1.208914e-06, 4.267867e-08, -6.194523e-10),
    16: (-1.162438, -1.023485e-01, 3.079195e-02, -7.603584e-03, 1.256642e-03, -1.310155e-04, 8.551019e-06, -3.398237e-07, 7.546098e-09, -7.225294e-11),
    17: (-4.871281, -5.272418e-02, 1.285932e-02, -2.66688e-03, 3.707189e-04, -3.272549e-05, 1.81861e-06, -6.209403e-08, 1.19632e-09, -9.897681e-12),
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
