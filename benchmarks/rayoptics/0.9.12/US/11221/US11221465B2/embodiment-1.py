"""US11221465B2/embodiment-1: miniature camera lens, 6 elements, 3.347 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.347 / 2.2
HALF_FIELD = 43.94

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.075, None),  # 1: stop
    (2.908, 0.22, (1.5445, 55.99)),
    (3.666, 0.03, None),
    (1.785, 0.398, (1.5445, 55.99)),
    (6.251, 0.219, None),  # 5
    (-4.699, 0.22, (1.6613, 20.37)),
    (-4.656, 0.395, None),
    (-2.255, 0.477, (1.5352, 56.09)),
    (-1.814, 0.196, None),
    (-1.996, 0.22, (1.6713, 19.24)),  # 10
    (-3.342, 0.044, None),
    (1.288, 0.847, (1.5352, 56.09)),
    (1.184, 0.926, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (3.2673, -1.4393e-02, 1.628e-01, 2.112e-01, -1.0662e+00, -1.2854e+00, 6.6206e+00, -5.4063e+00),
    3: (20.02, 1.89e-01, 2.5348e-01, -1.164e+00, -2.3346e-01, 1.6232e+00, 5.7825e+00, -1.2949e+01),
    4: (3.2755, 1.4039e-01, -1.7352e-01, -5.1151e-01, -6.7598e-01, 1.5548e+00, 3.8143e+00, -1.2192e+01),
    5: (-53.739, -1.0485e-01, -2.7942e-01, -1.1645e-01, 5.1097e-01, -1.7252e-01, -4.4764e+00, 6.2713e+00),
    6: (14.099, -1.688e-01, -1.9402e-01, 3.7152e-02, 6.7997e-01, 7.1341e-01, 1.5044e+00, -2.394e+00),
    7: (13.366, -4.3988e-02, -7.1679e-02, 2.0414e-01, 3.4614e-01, 1.0974e-02, 7.2158e-01, -7.996e-01),
    8: (-16.008, -1.4282e-01, 7.5146e-02, -2.6983e-02, -5.0071e-02, 2.9697e-02, 1.5811e-01, -1.5824e-01),
    9: (1.3177, -8.891e-02, 7.2577e-02, 2.1161e-02, -1.6459e-03, 3.5277e-04, 1.9603e-03, 1.7294e-03),
    10: (-38.951, -1.0877e-01, -2.333e-03, 7.2183e-03, -3.2025e-03, -6.0534e-03, 7.429e-04, 9.0318e-04),
    11: (-6.3959, 1.745e-02, -2.8026e-02, -1.6907e-03, 7.7798e-04, 4.8262e-04, 1.8005e-04, -4.3471e-05),
    12: (-13.083, -7.2978e-02, 1.1195e-02, 1.4318e-04, -4.6752e-05, -5.176e-06, -2.0366e-06, 3.2388e-07),
    13: (-4.5854, -4.7816e-02, 8.2606e-03, -1.0207e-03, 4.9517e-05, -3.773e-07, -5.7977e-08, 4.8827e-09),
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
