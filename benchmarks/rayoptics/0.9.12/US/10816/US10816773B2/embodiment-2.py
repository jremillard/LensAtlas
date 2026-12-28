"""US10816773B2/embodiment-2: miniature camera lens, 6 elements, 3.617 mm, f/2.05. RayOptics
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
EPD = 3.617 / 2.05
HALF_FIELD = 38.715

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.692, 0.215, (1.923, 18.9)),
    (1.282, 0.035, None),
    (1.343, 0.579, (1.544, 55.99)),
    (28.941, 0.151, None),  # 5
    (2.588, 0.22, (1.661, 20.37)),
    (2.598, 0.397, None),
    (-3.788, 0.329, (1.535, 56.09)),
    (-2.278, 0.353, None),
    (-0.903, 0.27, (1.671, 19.24)),  # 10
    (-1.109, 0.035, None),
    (2.4, 1.049, (1.755, 52.32)),
    (1.62, 0.757, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.80699, -1.2024e-01, 4.2154e-02, -6.7777e-02, -5.2002e-03, -2.1505e-03, 8.5085e-02, -5.6941e-02),
    3: (-2.5954, -1.4539e-01, 1.2831e-01, -1.0972e-01, -1.9923e-01, 2.1506e-01, 1.9667e-01, -2.1626e-01),
    4: (0.43195, -2.1556e-01, 2.0556e-01, -1.6207e-01, -1.6366e-01, 1.287e-01, 2.505e-01, -2.6763e-01),
    5: (0.0, -1.405e-01, 1.7493e-01, -1.5689e-01, 1.4478e-02, 3.9671e-02, -8.6111e-02, 3.7532e-02),
    6: (-5.3091, -2.0633e-01, 2.043e-03, 2.251e-02, 1.069e-02, -7.8715e-02, -1.1296e-01, 2.0922e-01),
    7: (-6.1069, -1.071e-01, -7.1792e-02, 5.4511e-02, 6.7862e-02, -1.1305e-01, -1.046e-01, 1.6251e-01),
    8: (0.0, -1.6073e-01, -1.4621e-02, -6.4295e-02, 3.4407e-02, 3.9771e-02, -3.5392e-02, -5.8276e-03),
    9: (2.9587, -1.2149e-01, 3.8401e-02, 2.2178e-02, -4.9192e-03, 1.8599e-02, 3.0889e-02, -1.399e-02),
    10: (-4.2681, -6.3845e-02, -9.8598e-03, -2.4986e-03, 1.0413e-02, -1.2732e-03, -8.6556e-03, 2.0176e-03),
    11: (-3.3629, -2.0677e-04, -2.3665e-02, 4.4293e-03, 1.1428e-03, 5.915e-04, 3.0108e-04, -1.5329e-04),
    12: (-19.479, -8.7696e-02, 1.7506e-02, 1.3082e-04, -1.4822e-04, -2.7187e-05, -6.6554e-06, 1.7578e-06),
    13: (-8.54, -3.9637e-02, 8.1398e-03, -1.2788e-03, 7.702e-05, -1.8417e-07, 2.1421e-07, -4.0797e-08),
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
