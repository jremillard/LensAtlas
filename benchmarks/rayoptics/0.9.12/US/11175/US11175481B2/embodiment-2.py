"""US11175481B2/embodiment-2: miniature camera lens, 6 elements, 3.364 mm, f/2.02. RayOptics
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
EPD = 3.364 / 2.02
HALF_FIELD = 41.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.498, 0.234, (1.671, 19.243)),
    (1.124, 0.162, None),
    (1.465, 0.25, (1.545, 55.987)),
    (2.084, 0.092, None),  # 5
    (1.877, 0.481, (1.487, 70.236)),
    (13.827, 0.397, None),
    (-15.189, 0.387, (1.535, 56.093)),
    (-2.25, 0.492, None),
    (-0.727, 0.233, (1.805, 25.425)),  # 10
    (-0.941, 0.03, None),
    (1.447, 0.739, (1.535, 56.093)),
    (1.17, 0.896, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.61994, -1.3108e-01, 1.8122e-01, -1.4318e-01, -1.2476e-02, 1.0384e-01, 1.7866e-01, -2.2986e-01),
    3: (-2.0172, -1.1613e-01, 2.5062e-01, -2.1093e-02, -3.0112e-01, 1.9989e-01, 6.5611e-01, -6.5003e-01),
    4: (0.60431, -2.6009e-01, 2.7262e-01, -1.5452e-01, -2.4595e-01, -2.1846e-02, 2.5498e-01, -1.0921e-01),
    5: (-24.032, 5.0312e-02, 6.9412e-02, -1.119e-02, 2.0717e-01, -2.8387e-01, -1.0482e+00, 1.1831e+00),
    6: (-1.7831, -1.5753e-01, 2.65e-01, -8.9223e-02, -5.884e-02, -3.0834e-02, -8.8971e-02, 6.4654e-02),
    7: (-159.48, -1.2425e-01, -1.1241e-02, -1.0133e-01, 3.936e-02, 4.7988e-02, -4.375e-02, -4.3777e-02),
    8: (-153.24, -1.2801e-01, -3.1125e-02, -7.0459e-02, -2.8504e-02, 3.5368e-02, 4.9884e-02, 1.2241e-02),
    9: (2.927, -8.2145e-02, 2.6911e-02, -2.5734e-03, -3.5482e-02, 1.3311e-02, 3.4701e-02, 1.4221e-02),
    10: (-2.8703, -8.4104e-02, -1.8584e-02, -1.7115e-02, 1.331e-02, 7.2085e-03, -2.4991e-03, -1.9777e-03),
    11: (-2.7663, -1.3459e-02, -2.0407e-02, 5.5806e-03, 2.5406e-03, 1.1791e-03, 7.6596e-04, 1.1529e-04),
    12: (-6.528, -1.2341e-01, 1.6121e-02, 1.4674e-03, 6.4163e-05, -6.3652e-06, -2.4509e-05, 2.6139e-06),
    13: (-4.0154, -6.4006e-02, 1.404e-02, -2.1227e-03, 1.161e-04, 2.8522e-06, -3.9664e-07, -3.0147e-08),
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
