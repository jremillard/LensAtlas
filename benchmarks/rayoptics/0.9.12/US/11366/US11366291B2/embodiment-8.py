"""US11366291B2/embodiment-8: miniature camera lens, 3 elements, 1.941 mm, f/2.44. RayOptics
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
EPD = 1.941 / 2.44
HALF_FIELD = 35.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (1.097, 0.632, (1.5405, 55.85)),
    (-3.42, 0.288, None),
    (-0.661, 0.184, (1.5603, 44.86)),
    (-2.457, 0.233, None),  # 5
    (0.778, 0.586, (1.6134, 55.86)),
    (1.224, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.181, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.46995, -1.8816e-01, 6.4441e-01, -4.2098e+01, 9.7533e+02, -1.4155e+04, 1.2842e+05, -7.1133e+05, 2.1978e+06, -2.9041e+06),
    3: (-21.931, -6.6373e-01, -6.3987e+00, 1.3667e+02, -1.9286e+03, 1.7193e+04, -9.6301e+04, 3.2862e+05, -6.2504e+05, 5.0758e+05),
    4: (0.24486, -3.0568e+00, 3.4422e+01, -3.0149e+02, 1.9846e+03, -2.6038e+03, -4.5699e+04, 2.8843e+05, -6.9726e+05, 6.3106e+05),
    5: (5.8746, -4.3456e+00, 3.7355e+01, -2.4896e+02, 1.339e+03, -4.3658e+03, 7.7474e+03, -6.0372e+03, -3.4781e+02, 2.1935e+03),
    6: (-8.7446, -2.0035e-01, -5.8822e-01, 2.3349e+00, -3.3212e+00, 2.0621e+00, -6.2455e-02, -6.328e-01, 3.2388e-01, -5.2529e-02),
    7: (-0.52082, -3.9666e-01, -4.8802e-02, 5.1212e-01, -5.9032e-01, 3.3093e-01, -9.5561e-02, 9.7262e-03, 1.4177e-03, -3.2532e-04),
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
