"""US12061319B2/embodiment-3: miniature camera lens, 8 elements, 6.592 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 6.592 / 1.8
HALF_FIELD = 41.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.866, None),  # 1: stop
    (2.274, 0.947, (1.5267, 76.6)),
    (6.057, 0.042, None),
    (5.135, 0.26, (1.67, 19.39)),
    (3.993, 0.283, None),  # 5
    (8.469, 0.344, (1.5444, 55.82)),
    (10.809, 0.314, None),
    (36.054, 0.367, (1.5661, 37.71)),
    (64.568, 0.359, None),
    (24.321, 0.352, (1.6153, 25.94)),  # 10
    (11.616, 0.481, None),
    (12.448, 0.471, (1.5661, 37.7)),
    (3074.188, 0.454, None),
    (5.045, 0.701, (1.5346, 55.69)),
    (7.553, 0.497, None),  # 15
    (-14.314, 0.586, (1.5444, 55.82)),
    (3.757, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.414, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.12049, 1.5056e-03, -5.5664e-04, 3.2057e-03, -5.232e-03, 4.7065e-03, -2.5048e-03, 7.8046e-04, -1.3225e-04, 9.2915e-06),
    3: (-23.677, -1.4744e-02, 3.2234e-02, -3.3422e-02, 2.5493e-02, -1.4419e-02, 5.7118e-03, -1.4603e-03, 2.1087e-04, -1.2785e-05),
    4: (0.3982, -2.9979e-02, 3.867e-02, -3.1993e-02, 2.1468e-02, -1.0308e-02, 3.3128e-03, -5.7521e-04, 2.3532e-05, 4.1884e-06),
    5: (-1.3657, -5.148e-03, 1.8203e-02, -1.9462e-02, 2.6862e-02, -2.8728e-02, 2.1304e-02, -9.8539e-03, 2.5942e-03, -2.9602e-04),
    6: (13.914, -1.5351e-02, 8.1518e-03, -2.0484e-02, 3.8575e-02, -4.3368e-02, 3.088e-02, -1.3272e-02, 3.1915e-03, -3.2689e-04),
    7: (46.581, -1.6857e-02, -3.6054e-03, 1.4352e-02, -3.4209e-02, 4.9062e-02, -4.1869e-02, 2.1261e-02, -5.9071e-03, 6.9532e-04),
    8: (99.0, -2.6767e-02, 4.9909e-03, -2.2727e-02, 3.0573e-02, -2.9757e-02, 1.9269e-02, -7.848e-03, 1.804e-03, -1.811e-04),
    9: (99.0, -2.48e-02, -4.4223e-03, 1.6337e-02, -3.5949e-02, 3.8532e-02, -2.4774e-02, 9.6262e-03, -2.0876e-03, 1.9437e-04),
    10: (-98.647, -4.7323e-02, -8.2154e-03, 4.0153e-02, -6.0956e-02, 5.1666e-02, -2.7178e-02, 8.683e-03, -1.539e-03, 1.1567e-04),
    11: (-90.354, -4.1537e-02, 7.1902e-03, -2.7581e-03, 1.3121e-03, -7.8625e-04, 3.1741e-04, -6.6315e-05, 6.8379e-06, -2.8412e-07),
    12: (-14.86, -3.0981e-03, -6.195e-03, 2.4846e-04, 1.0727e-03, -6.6433e-04, 1.7517e-04, -2.3059e-05, 1.5027e-06, -3.8861e-08),
    13: (99.0, -8.9668e-04, -1.4591e-02, 9.1225e-03, -3.1725e-03, 6.362e-04, -7.3401e-05, 4.6607e-06, -1.4061e-07, 1.2241e-09),
    14: (-3.329, -1.2404e-02, -1.8042e-02, 7.3169e-03, -1.448e-03, 1.7325e-04, -1.2947e-05, 5.9047e-07, -1.5036e-08, 1.6334e-10),
    15: (-31.415, 4.1309e-03, -1.8714e-02, 6.626e-03, -1.1978e-03, 1.2671e-04, -8.1389e-06, 3.1588e-07, -6.9235e-09, 6.6998e-11),
    16: (-7.8026, -7.7692e-02, 2.7106e-02, -5.1873e-03, 6.191e-04, -4.7551e-05, 2.356e-06, -7.2937e-08, 1.2851e-09, -9.8452e-12),
    17: (-19.212, -5.0229e-02, 1.6774e-02, -3.1358e-03, 3.5452e-04, -2.5232e-05, 1.133e-06, -3.1042e-08, 4.7266e-10, -3.0599e-12),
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
