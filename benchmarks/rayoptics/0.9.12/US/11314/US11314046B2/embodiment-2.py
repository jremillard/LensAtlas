"""US11314046B2/embodiment-2: miniature camera lens, 6 elements, 5.424 mm, f/1.75. RayOptics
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
EPD = 5.424 / 1.75
HALF_FIELD = 36.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.553, None),  # 1: stop
    (2.318, 0.973, (1.5444, 55.82)),
    (5.466, 0.065, None),
    (5.199, 0.825, (1.6701, 19.39)),
    (4.451, 0.295, None),  # 5
    (170.998, 0.25, (1.5444, 55.82)),
    (-14.779, 0.317, None),
    (-7.951, 0.292, (1.6449, 22.54)),
    (491.161, 0.306, None),
    (11.392, 1.3, (1.5444, 55.82)),  # 10
    (-2.293, 0.504, None),
    (-5.159, 0.728, (1.5444, 55.82)),
    (2.652, 0.447, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.334, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.36812, 1.869e-03, 3.2495e-03, -3.905e-03, 2.9258e-03, -4.7658e-04, -8.2853e-04, 6.1712e-04, -1.7555e-04, 1.7969e-05),
    3: (-52.284, -2.7362e-02, 1.6781e-02, -2.851e-03, -1.1049e-02, 1.7184e-02, -1.3777e-02, 6.4484e-03, -1.6615e-03, 1.8062e-04),
    4: (-14.46, -4.5744e-02, 2.8859e-02, -7.1397e-03, -6.0478e-03, 1.0293e-02, -8.598e-03, 4.502e-03, -1.3355e-03, 1.6706e-04),
    5: (4.3724, -1.4356e-02, 5.7129e-03, 2.0846e-03, -5.2573e-03, 5.1403e-03, -2.8604e-03, 1.0207e-03, -2.1032e-04, 9.3616e-08),
    6: (-501.0, -1.2847e-02, -6.012e-04, 4.0094e-03, -1.2294e-02, 1.4295e-02, -9.7508e-03, 3.8476e-03, -8.5027e-04, 7.3142e-05),
    7: (-378.41, -1.4446e-02, -4.7827e-05, 2.3046e-03, -4.216e-03, 2.2772e-03, -1.117e-03, 2.0884e-04, -3.2727e-05, 6.0933e-06),
    8: (29.906, -5.2724e-02, 1.4607e-02, -9.3373e-03, 7.8465e-03, -6.3109e-03, 3.0981e-03, -8.7807e-04, 1.1007e-04, -1.2967e-05),
    9: (-195.38, -5.653e-02, 1.0189e-02, -3.2729e-03, 3.0637e-03, -2.7215e-03, 1.4033e-03, -3.7049e-04, 4.7222e-05, -2.2455e-06),
    10: (-199.67, 1.0296e-02, -8.3687e-03, 2.1342e-03, 7.7102e-05, -2.2331e-04, 6.89e-05, -1.0563e-05, 8.2698e-07, -2.6808e-08),
    11: (-2.5217, 1.9668e-02, -6.2134e-03, 5.5672e-04, 3.8014e-04, -1.35e-04, 1.9065e-05, -1.3619e-06, 4.8023e-08, -7.9139e-10),
    12: (-9.0933, -2.6195e-02, 9.1322e-04, 1.3724e-03, -2.9943e-04, 3.0994e-05, -1.8745e-06, 6.7692e-08, -1.3587e-09, 1.1982e-11),
    13: (-7.1287, -2.7775e-02, 7.0165e-03, -1.3028e-03, 1.6721e-04, -1.4333e-05, 7.5558e-07, -2.1677e-08, 2.6503e-10, -5.5539e-13),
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
