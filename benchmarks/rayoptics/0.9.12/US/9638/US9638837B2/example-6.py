"""US9638837B2/example-6: miniature camera lens, 5 elements, 2.94 mm, f/2.45. RayOptics 0.9.12.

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
    (0.0, -0.15, None),  # 1: stop
    (1.135, 0.402, (1.544, 55.57)),
    (-7.758, 0.024, None),
    (14.361, 0.182, (1.635, 23.97)),
    (1.664, 0.237, None),  # 5
    (60.792, 0.288, (1.544, 55.57)),
    (-7.344, 0.31, None),
    (-2.58, 0.329, (1.544, 55.57)),
    (-3.013, 0.177, None),
    (1.32, 0.548, (1.535, 56.16)),  # 10
    (1.009, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.555, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.922, 1.5e-01, -1.096e-01, 5.574e-01, -1.784e+00, 7.968e-01, 0.0, 0.0),
    3: (0.0, 3.445e-01, -8.47e-01, -1.35e-01, 1.325e+00, -1.202e+00, 0.0, 0.0),
    4: (-51.59, 3.002e-01, -3.382e-01, -9.178e-01, 1.536e+00, 1.414e+00, -1.325e+00, 0.0),
    5: (0.0, 1.546e-02, 5.754e-01, -1.004e+00, 9.362e-01, 5.633e-01, 5.135e-01, 0.0),
    6: (0.0, -2.204e-01, 2.471e-01, 1.703e-01, 8.341e-01, -1.304e+00, 1.425e+00, 0.0),
    7: (64.9, -2.026e-01, 1.008e-01, 1.815e-01, -4.455e-01, 6.4e-01, 1.016e+00, 0.0),
    8: (-3.45, 1.997e-01, -7.705e-01, 5.555e-01, -3.66e-01, -1.471e-01, 2.387e-01, -9.877e-01),
    9: (1.976, 8.264e-03, 1.027e-01, -1.898e-01, 2.966e-02, 1.682e-02, 1.046e-02, -2.218e-02),
    10: (-10.73, -2.461e-01, 1.12e-01, -8.282e-03, -6.046e-03, -2.366e-03, 2.666e-04, 3.464e-04),
    11: (-4.867, -1.64e-01, 8.485e-02, -3.173e-02, 5.803e-03, -6.067e-05, -1.248e-04, 8.594e-06),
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
