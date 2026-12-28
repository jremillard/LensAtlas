"""US11435556B2/table-9: miniature camera lens, 6 elements, 6.445 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 6.445 / 2.6
HALF_FIELD = 22.555

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.532, None),  # 1: stop
    (1.667, 0.501, (1.5831, 59.38)),
    (11.373, 0.062, None),
    (5.875, 0.647, (1.5444, 55.82)),
    (8.827, 0.104, None),  # 5
    (-10.95, 0.23, (1.661, 20.53)),
    (6.737, 0.247, None),
    (164.784, 0.23, (1.5444, 55.82)),
    (4.053, 1.273, None),
    (-7.292, 0.463, (1.661, 20.53)),  # 10
    (-4.466, 0.731, None),
    (-2.527, 0.478, (1.5346, 55.69)),
    (-9.616, 0.392, None),
    (0.0, 0.2, (1.5168, 64.17)),
    (0.0, 0.127, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.71581, -1.4422e-02, 5.2541e-02, -4.4947e-02, 4.0386e-02, -3.8222e-03, -9.8095e-03, 2.2113e-03),
    3: (82.74, -1.5676e-02, 1.846e-01, -1.9257e-02, -1.2666e-02, 6.9348e-03, -3.746e-02, 1.4691e-02),
    4: (-18.567, 3.9552e-02, 1.4291e-01, 1.2013e-01, -1.532e-01, -6.0609e-02, 1.2618e-01, -4.4371e-02),
    5: (-90.022, -1.6279e-01, 1.9977e-01, 4.8315e-02, -1.3522e-01, -5.2775e-02, 1.0458e-01, -3.3008e-02),
    6: (-80.821, -1.1281e-01, 3.9557e-01, -1.6843e-01, -1.9728e-01, 1.6035e-01, -4.8726e-02, 1.0887e-02),
    7: (-460.01, 1.9224e-01, 1.0134e-02, 2.4312e-01, 3.0386e-01, -2.2234e+00, 3.8819e+00, -2.3887e+00),
    8: (89.984, -8.7625e-02, -2.0756e-01, 1.1995e+00, -2.4937e+00, 2.3274e+00, -1.4995e-01, -9.7369e-01),
    9: (-40.95, 2.098e-02, 4.8476e-02, -2.0875e-01, 6.3219e-01, -8.7349e-01, 4.8579e-01, -8.1883e-02),
    10: (8.3354, -2.2919e-02, -1.705e-02, 5.1475e-03, -3.0689e-03, 7.6554e-04, -4.2767e-05, 7.5656e-05),
    11: (-31.671, -6.8832e-02, 1.3403e-02, -1.0071e-02, 2.9568e-03, -1.696e-04, -2.6894e-04, 9.1872e-05),
    12: (-0.52803, -9.3346e-02, 4.6082e-02, -7.0397e-03, -6.7829e-04, 4.3397e-04, -5.2808e-05, 1.6581e-06),
    13: (5.097, -1.4018e-01, 5.8151e-02, -1.161e-02, 5.2355e-04, 2.6586e-04, -6.5589e-05, 5.1825e-06),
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
