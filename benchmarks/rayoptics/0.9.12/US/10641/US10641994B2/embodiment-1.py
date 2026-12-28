"""US10641994B2/embodiment-1: miniature camera lens, 6 elements, 4.202 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.202 / 1.9
HALF_FIELD = 39.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.278, None),  # 1: stop
    (1.992, 0.382, (1.6511, 38)),
    (3.288, 0.061, None),
    (5.072, 0.659, (1.7086, 55.9)),
    (45.142, 0.031, None),  # 5
    (6.29, 0.238, (1.6699, 23.5)),
    (2.622, 0.227, None),
    (9.917, 0.408, (1.5219, 55.8)),
    (-9.758, 0.393, None),
    (-4.041, 0.442, (1.6474, 21.4)),  # 10
    (-8.596, 0.334, None),
    (1.124, 0.676, (1.5245, 55.7)),
    (0.996, 0.583, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.578, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20487, -1.2699579e-02, 4.490503e-03, -1.3420136e-02, 1.4132451e-02, -9.848587e-03, 3.749456e-03, -1.18e-03),
    3: (3.2231, -2.5317599e-02, -4.599961e-02, 4.1794925e-02, 5.534923e-03, -1.3680201e-02, 3.180828e-03, -1.664806e-03),
    4: (-2.2947, 1.3549238e-02, -3.7500252e-02, 7.753872e-03, 4.4344906e-02, -2.3352281e-02, -1.247479e-03, -3.00186e-04),
    5: (1237.7, -1.4458108e-02, 9.874294e-03, -1.2871615e-01, 7.4560721e-02, 1.4941845e-02, -1.4564226e-02, 3.14232e-04),
    6: (9.547, -1.2031665e-01, 3.368659e-03, -3.6451854e-02, -3.1611557e-02, 8.6958597e-02, -3.1155906e-02, 1.48439e-04),
    7: (-14.071, -1.1981133e-02, 3.6659744e-02, -1.2741003e-01, 1.9526705e-01, -1.3051287e-01, 3.2506586e-02, 9.68243e-04),
    8: (-6.8579, -2.8635757e-02, -1.4751433e-02, 7.3048534e-02, -5.5654106e-02, -4.54053e-04, 2.6e-02, -1.3e-02),
    9: (25.428, -2.1844476e-02, -6.4267304e-02, 1.3062447e-01, -9.7046987e-02, 4.1572652e-02, -7.31e-03, -1.2e-04),
    10: (-55.502, 1.1051273e-01, -2.9096806e-01, 3.9525808e-01, -4.3805505e-01, 3.05e-01, -1.16e-01, 1.81e-02),
    11: (-132.13, -1.0211335e-01, 2.0686057e-01, -2.6252897e-01, 1.75e-01, -6.52e-02, 1.27e-02, -9.87e-04),
    12: (-6.3227, -1.0211335e-01, 2.9131537e-02, -3.475991e-03, 4.20321e-05, 4.70367e-05, 2.78e-06, -1.04e-06),
    13: (-4.7982, -1.3192204e-01, 1.6838296e-02, -2.659274e-03, 1.88e-04, 2.71e-06, -7.77e-07, 1.12e-09),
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
