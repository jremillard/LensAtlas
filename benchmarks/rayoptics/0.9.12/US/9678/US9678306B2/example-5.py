"""US9678306B2/example-5: miniature camera lens, 5 elements, 2.79 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 2.79 / 2.3
HALF_FIELD = 39.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.083, None),  # 1: stop
    (1.631, 0.344, (1.544, 55.57)),
    (2.516, 0.057, None),
    (1.851, 0.355, (1.544, 55.57)),
    (-18.415, 0.06, None),  # 5
    (-3.56, 0.19, (1.614, 25.58)),
    (8.52, 0.236, None),
    (0.0, 0.228, (1.544, 55.57)),
    (0.0, 0.17, None),
    (100.0, 0.472, (1.544, 55.57)),  # 10
    (-0.798, 0.066, None),
    (97.4943, 0.416, (1.535, 56.16)),
    (0.7102, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.546, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.84, 2.975e-01, -9.246e-01, 1.689e+00, -2.738e+00, 9.089e-01, -1.764e-01),
    3: (0.0, -3.67e-01, -5.333e-01, -8.243e-01, 4.297e+00, -8.083e+00, 6.222e+00),
    4: (0.0, -2.176e-01, -5.778e-01, 1.199e+00, -9.094e+00, 2.071e+01, -1.542e+01),
    5: (0.0, -1.654e-01, 6.986e-02, 5.091e-01, -4.473e+00, 6.355e+00, -2.929e+00),
    6: (-1.211, -3.374e-01, 1.589e-01, 2.073e+00, -4.748e+00, 3.348e+00, 0.0),
    7: (100.0, -1.004e-01, -4.343e-02, 5.764e-01, -7.692e-01, 3.433e-01, 0.0),
    8: (0.0, -1.367e-01, 1.488e-01, -1.049e+00, 2.515e+00, -2.702e+00, 1.075e+00),
    9: (0.0, -3.587e-01, 1.214e-01, 4.48e-02, 1.02e-01, 0.0, 0.0),
    10: (0.0, -1.444e-01, -2.202e-02, 9.519e-02, -3.684e-02, 0.0, 0.0),
    11: (-5.99, -1.503e-01, 4.896e-01, -7.689e-01, 6.194e-01, -2.221e-01, 2.482e-02),
    12: (0.0, -1.959e-01, -1.731e-02, 5.261e-02, -1.485e-03, 3.141e-04, -1.925e-03),
    13: (-5.659, -1.73e-01, 1.001e-01, -4.696e-02, 1.435e-02, -2.552e-03, 1.897e-04),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
