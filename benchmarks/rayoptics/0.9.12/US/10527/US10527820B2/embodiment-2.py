"""US10527820B2/embodiment-2: miniature camera lens, 6 elements, 3.878 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.878 / 2.1
HALF_FIELD = 38.175

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (1.7941, 0.23, (1.6397, 23.53)),
    (1.051, 0.03, None),
    (1.1644, 0.648, (1.5445, 55.99)),
    (-36.1168, 0.399, None),  # 5
    (3.6317, 0.23, (1.6713, 19.24)),
    (3.3296, 0.497, None),
    (-1.5308, 0.404, (1.788, 47.37)),
    (-1.6744, 0.03, None),
    (3.1247, 0.695, (1.5352, 56.09)),  # 10
    (-7.0786, 0.627, None),
    (-2.6396, 0.23, (1.788, 47.37)),
    (5.7418, 0.139, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.3501, -1.8442e-02, 1.8915e-02, -3.6012e-02, -1.205e-01, 2.585e-01, -2.0549e-01, 6.196e-02),
    3: (-5.6816, 5.6411e-03, 3.7711e-02, -2.4359e-01, 3.8421e-01, -3.5538e-01, 1.6567e-01, -2.8198e-02),
    4: (-6.3471, 7.5756e-02, 2.2281e-02, -1.1438e-01, 1.6357e-01, -8.012e-02, -1.2737e-02, 1.267e-02),
    5: (87.014, -7.3632e-02, 3.2307e-03, 8.8147e-02, -2.0275e-01, 3.1312e-01, -2.3007e-01, 5.7262e-02),
    6: (9.4451, -2.0343e-01, -7.3394e-02, 3.7356e-02, 1.3264e-02, -8.5417e-03, 4.0403e-02, -3.1101e-02),
    7: (4.6051, -1.2518e-01, -6.9002e-02, 3.9489e-02, 1.8846e-02, -4.0384e-03, -1.5255e-02, 1.2084e-02),
    8: (0.55913, 1.5496e-01, -6.8786e-02, 4.8804e-02, -6.1618e-05, -1.3112e-02, -4.0844e-03, 8.0208e-03),
    9: (-1.3458, -2.5459e-02, 2.3992e-02, -3.2484e-03, 6.7619e-04, 4.0963e-04, 3.6949e-05, -1.9896e-04),
    10: (-25.025, -1.9835e-02, 8.8964e-03, -2.5828e-03, -3.6681e-04, 1.6451e-04, 5.2226e-05, -1.4725e-05),
    11: (8.0356, 4.7534e-02, -2.1724e-02, 2.4498e-03, 1.7358e-04, -1.6065e-04, -2.2116e-05, 1.3695e-05),
    12: (-12.569, -3.5535e-02, 2.2616e-03, -5.4287e-04, -3.2347e-04, -2.4461e-05, 6.8072e-06, 5.5411e-06),
    13: (3.5021, -4.653e-02, 5.8475e-03, -1.0736e-03, 6.4844e-05, 5.9419e-06, 3.1572e-07, -1.4535e-07),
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
