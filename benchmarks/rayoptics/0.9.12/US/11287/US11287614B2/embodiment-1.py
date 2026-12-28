"""US11287614B2/embodiment-1: miniature camera lens, 6 elements, 3.67 mm, f/1.87. RayOptics 0.9.12.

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
EPD = 3.67 / 1.87
HALF_FIELD = 40.735

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.031, None),  # 1: stop
    (4.636, 0.307, (1.5463, 55.82)),
    (-8.784, 0.043, None),
    (2.368, 0.24, (1.6782, 19.24)),
    (1.972, 0.421, None),  # 5
    (35.572, 0.536, (1.5467, 55.82)),
    (35.382, 0.031, None),
    (6.286, 0.263, (1.6782, 19.24)),
    (6.045, 0.24, None),
    (8.409, 0.399, (1.5467, 55.82)),  # 10
    (-1.698, 0.58, None),
    (-14.959, 0.398, (1.5461, 56.03)),
    (1.508, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.728, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.73649, -2.7188e-02, 9.6494e-03, -1.5468e-01, 3.0118e-01, -3.21e-01, 1.8864e-01, -5.6468e-02),
    3: (-207.84, -2.0895e-01, 4.0303e-01, -4.9445e-01, 3.4544e-01, -1.5756e-01, 3.4466e-02, -3.0523e-03),
    4: (-5.4501, -3.4146e-01, 5.534e-01, -4.5738e-01, 4.558e-02, 2.0425e-01, -8.823e-02, 2.1461e-03),
    5: (-5.2049, -2.5309e-01, 3.6265e-01, -6.8887e-01, 1.5859e+00, -2.2631e+00, 1.6419e+00, -3.4496e-01),
    6: (1249.2, -4.2798e-02, -9.2841e-02, 2.8728e-01, -8.7034e-01, 1.5927e+00, -1.4073e+00, 4.4807e-01),
    7: (-125620.0, -3.5564e-01, -1.7818e-01, 1.2027e+00, -2.4524e+00, 2.4535e+00, -1.1846e+00, 2.0942e-01),
    8: (-225.67, -4.9851e-01, 1.8153e-01, 8.5532e-02, 5.7356e-01, -1.8917e+00, 1.8897e+00, -6.1275e-01),
    9: (-5.415, -3.3705e-01, 2.3504e-02, 3.4193e-01, -4.1648e-01, 1.8246e-01, -2.715e-02, 1.1311e-02),
    10: (43.426, -1.636e-02, -1.6242e-01, -7.3101e-02, 3.262e-01, -3.3158e-01, 1.3961e-01, -2.1672e-02),
    11: (-6.3415, 6.1802e-03, -1.8745e-02, -9.8313e-02, 1.4921e-01, -7.6973e-02, 1.774e-02, -1.7253e-03),
    12: (35.815, -2.9715e-01, 1.319e-01, 2.4017e-03, -1.4802e-02, 4.2441e-03, -4.9825e-04, 1.9594e-05),
    13: (-6.8036, -1.7444e-01, 1.1776e-01, -5.011e-02, 1.3848e-02, -2.4011e-03, 2.3652e-04, -1.0026e-05),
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
