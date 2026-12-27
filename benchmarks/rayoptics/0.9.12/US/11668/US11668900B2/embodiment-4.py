"""US11668900B2/embodiment-4: wide-angle lens, 5 elements, 1.964 mm, f/2.45. RayOptics 0.9.12.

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
EPD = 1.964 / 2.45
HALF_FIELD = 52.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.009, None),  # 1: stop
    (2.693, 0.328, (1.5444, 55.82)),
    (9.394, 0.057, None),
    (-4.036, 0.229, (1.5444, 55.82)),
    (-3.687, 0.031, None),  # 5
    (1.128, 0.232, (1.67, 19.39)),
    (1.568, 0.318, None),
    (-0.992, 0.662, (1.5346, 55.69)),
    (-0.39, 0.031, None),
    (3.847, 0.372, (1.67, 19.39)),  # 10
    (0.52, 0.478, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-10.044, -2.2912e-01, 1.9018e+00, -9.6662e+01, 2.2392e+03, -3.1642e+04, 2.7675e+05, -1.4672e+06, 4.3239e+06, -5.4437e+06),
    3: (4.5885, -5.3329e-01, -2.1119e+00, -4.0354e+00, 1.0398e+02, -1.8174e+03, 1.6676e+04, -8.5689e+04, 2.2371e+05, -2.2602e+05),
    4: (18.271, -9.8568e-02, 2.0501e+00, -1.2816e+02, 2.1237e+03, -2.1112e+04, 1.297e+05, -4.8222e+05, 9.8001e+05, -8.2362e+05),
    5: (9.3926, -3.5371e+00, 3.9755e+01, -3.2863e+02, 1.9317e+03, -7.6388e+03, 2.0087e+04, -3.4746e+04, 3.6388e+04, -1.7283e+04),
    6: (-31.601, -7.4977e-01, 5.8419e+00, -5.0952e+01, 2.9371e+02, -1.1653e+03, 3.1781e+03, -5.6492e+03, 5.7703e+03, -2.5185e+03),
    7: (-0.24299, -2.7152e-01, -1.5208e+00, 1.1421e+01, -4.7593e+01, 1.2648e+02, -2.1249e+02, 2.146e+02, -1.1646e+02, 2.5046e+01),
    8: (-0.11629, 1.3651e-01, 2.5741e+00, -2.125e+01, 1.1002e+02, -3.2659e+02, 5.8183e+02, -6.2386e+02, 3.7516e+02, -9.8087e+01),
    9: (-3.6457, -1.4717e+00, 8.6665e+00, -4.4652e+01, 1.5305e+02, -3.463e+02, 5.1336e+02, -4.7716e+02, 2.5112e+02, -5.6791e+01),
    10: (-92.204, 6.7687e-01, -2.6475e+00, 5.2217e+00, -6.6435e+00, 5.5889e+00, -3.0709e+00, 1.0492e+00, -2.0034e-01, 1.6218e-02),
    11: (-7.8912, 1.4977e-01, -6.4611e-01, 1.0031e+00, -9.3485e-01, 5.5653e-01, -2.1276e-01, 5.0411e-02, -6.7295e-03, 3.8662e-04),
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
