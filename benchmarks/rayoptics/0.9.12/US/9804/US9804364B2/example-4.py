"""US9804364B2/example-4: miniature camera lens, 6 elements, 6.776 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.776 / 2.45
HALF_FIELD = 41.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-280.675, 1.373, (1.5438, 55.57)),  # 1
    (-11.717, 0.231, None),
    (0.0, 0.113, None),  # 3: stop
    (11.876, 1.086, (1.5438, 55.57)),
    (-4.375, 0.04, None),  # 5
    (7.551, 0.6, (1.6142, 25.58)),
    (3.349, 1.164, None),
    (-5.264, 0.7, (1.6142, 25.58)),
    (25.631, 0.118, None),
    (27.285, 1.88, (1.5346, 56.16)),  # 10
    (-1.915, 0.705, None),
    (20.516, 0.95, (1.5346, 56.16)),
    (2.097, 1.3, None),
    (0.0, 0.3, (1.567, 37.8)),
    (0.0, 0.26, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.83e-03, 2.318e-04, -5.473e-06, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 2.692e-03, -8.471e-05, 9.967e-05, 0.0, 0.0, 0.0, 0.0),
    4: (0.69, 6.666e-03, -1.511e-03, 3.054e-04, -1.955e-04, 0.0, 0.0, 0.0),
    5: (3.341, 1.598e-02, -7.374e-03, 1.836e-03, -2.417e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.245e-02, -3.02e-04, -1.349e-03, 4.384e-04, -4.986e-05, 0.0, 0.0),
    7: (-4.982, -1.017e-02, 4.467e-03, -2.378e-03, 4.997e-04, -5.187e-05, 0.0, 0.0),
    8: (0.0, -1.718e-02, -8.549e-04, 8.395e-04, -1.324e-04, 3.13e-06, 0.0, 0.0),
    9: (0.0, -1.944e-02, 2.333e-04, 5.726e-05, -8.707e-06, 3.186e-06, 0.0, 0.0),
    10: (0.0, -9.262e-03, 2.314e-04, -1.765e-04, 5.809e-05, -4.349e-06, 0.0, 0.0),
    11: (-2.999, -1.446e-02, 3.133e-03, -5.899e-04, 8.688e-05, -4.779e-06, -7.517e-08, 9.253e-09),
    12: (0.0, -1.116e-02, 8.14e-04, -1.782e-05, 3.679e-08, -3.628e-08, 2.337e-09, -3.692e-11),
    13: (-4.621, -9.26e-03, 9.985e-04, -7.686e-05, 3.571e-06, -8.915e-08, 8.99e-10, 0.0),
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
