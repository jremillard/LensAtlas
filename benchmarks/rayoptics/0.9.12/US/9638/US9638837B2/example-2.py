"""US9638837B2/example-2: miniature camera lens, 5 elements, 2.94 mm, f/2.45. RayOptics 0.9.12.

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
EPD = 2.94 / 2.45
HALF_FIELD = 37.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.13, None),  # 1: stop
    (1.114, 0.36, (1.544, 55.57)),
    (-8.285, 0.024, None),
    (8.421, 0.23, (1.635, 23.97)),
    (1.4, 0.215, None),  # 5
    (8.294, 0.282, (1.544, 55.57)),
    (-6.616, 0.263, None),
    (-1.771, 0.272, (1.544, 55.57)),
    (-1.966, 0.287, None),
    (1.561, 0.54, (1.535, 56.16)),  # 10
    (1.0247, 0.18, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.523, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.833, 1.536e-01, -1.202e-01, 5.299e-01, -1.836e+00, 7.104e-01, 0.0, 0.0),
    3: (0.0, 3.515e-01, -8.398e-01, -1.431e-01, 1.277e+00, -1.318e+00, 0.0, 0.0),
    4: (-91.53, 2.937e-01, -3.507e-01, -9.248e-01, 1.537e+00, 1.389e+00, -1.427e+00, 0.0),
    5: (0.0, 3.915e-03, 5.71e-01, -9.806e-01, 1.012e+00, 4.396e-01, -1.301e+00, 0.0),
    6: (85.01, -2.085e-01, 3.019e-01, 2.411e-01, 8.279e-01, -1.542e+00, 8.343e-01, 0.0),
    7: (59.51, -2.034e-01, 8.271e-02, 1.645e-01, -4.388e-01, 7.403e-01, 1.414e+00, 0.0),
    8: (-0.4781, 1.602e-01, -7.586e-01, 6.248e-01, -4.188e-01, -2.881e-01, 6.192e-02, -8.097e-01),
    9: (1.007, 4.013e-02, 1.137e-01, -1.831e-01, 3.814e-02, 2.579e-02, 1.484e-02, -2.438e-02),
    10: (-16.57, -2.696e-01, 1.116e-01, -7.084e-03, -5.749e-03, -2.362e-03, 2.36e-04, 3.235e-04),
    11: (-6.059, -1.62e-01, 8.049e-02, -3.218e-02, 5.902e-03, -3.198e-05, -1.356e-04, 1.194e-06),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
