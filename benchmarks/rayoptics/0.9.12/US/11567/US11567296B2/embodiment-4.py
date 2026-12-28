"""US11567296B2/embodiment-4: miniature camera lens, 4 elements, 2.703 mm, f/2.01. RayOptics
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
EPD = 2.703 / 2.01
HALF_FIELD = 39.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.135, None),  # 1: stop
    (1.426, 0.644, (1.5444, 55.82)),
    (6.474, 0.403, None),
    (-4.394, 0.23, (1.661, 20.53)),
    (8.49, 0.056, None),  # 5
    (-8.906, 0.858, (1.5444, 55.82)),
    (-0.716, 0.05, None),
    (4.271, 0.493, (1.5346, 55.69)),
    (0.717, 0.382, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.523, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.1596, 2.6195e-01, 1.3491e-01, -2.1258e+00, 8.0486e+00, -1.9286e+01, 2.778e+01, -1.7616e+01),
    3: (71.537, -1.9032e-01, 5.5613e-01, -2.667e+00, 7.3471e+00, -1.9676e+01, 3.4999e+01, -2.6211e+01),
    4: (24.538, -5.0011e-01, 3.9754e-01, -2.4278e+00, 1.1056e+01, -2.9632e+01, 4.485e+01, -2.6771e+01),
    5: (-935.94, -3.9242e-01, 3.9976e-01, -6.1644e-01, 1.7112e+00, -2.837e+00, 2.7179e+00, -1.053e+00),
    6: (65.394, -1.1846e-01, 1.0404e-01, 5.8618e-01, -1.1836e+00, 1.0437e+00, -4.984e-01, 1.1056e-01),
    7: (-3.7112, -4.3583e-01, 1.0276e+00, -1.9491e+00, 2.4773e+00, -1.6979e+00, 5.7736e-01, -7.7499e-02),
    8: (-267.21, -1.1706e-01, -9.5612e-03, 8.9382e-02, -5.7659e-02, 1.6046e-02, -1.8574e-03, 3.4521e-05),
    9: (-5.1768, -1.5379e-01, 1.1955e-01, -7.3702e-02, 3.0717e-02, -7.9318e-03, 1.1286e-03, -6.7516e-05),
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
