"""US9417432B2/example-4: miniature camera lens, 5 elements, 4.575 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 4.575 / 2.04
HALF_FIELD = 38.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.35, None),  # 1: stop
    (1.9, 0.71, (1.5438, 55.57)),
    (30.266, 0.063, None),
    (5.194, 0.2, (1.6349, 23.97)),
    (2.218, 0.532, None),  # 5
    (17.178, 0.729, (1.5346, 56.16)),
    (-27.434, 0.606, None),
    (64.334, 0.658, (1.5348, 55.66)),
    (-1.994, 0.471, None),
    (-10.384, 0.5, (1.5348, 55.66)),  # 10
    (1.628, 0.32, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.557, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.933e-03, 9.998e-03, -1.509e-02, 1.595e-02, -6.014e-03, 0.0, 0.0),
    3: (0.0, -9.289e-02, 2.24e-01, -2.319e-01, 1.151e-01, -2.569e-02, 0.0, 0.0),
    4: (0.0, -2.18e-01, 4.126e-01, -4.042e-01, 1.9e-01, -3.645e-02, 0.0, 0.0),
    5: (0.0, -1.453e-01, 2.603e-01, -2.298e-01, 1.038e-01, -1.473e-02, 0.0, 0.0),
    6: (0.0, -4.943e-02, -9.577e-03, 2.753e-02, -2.147e-02, 6.679e-03, 0.0, 0.0),
    7: (0.0, -3.596e-02, -3.545e-02, 3.221e-02, -1.469e-02, 2.891e-03, 0.0, 0.0),
    8: (0.0, 4.952e-02, -4.551e-02, 1.558e-02, -3.504e-03, 3.413e-04, 0.0, 0.0),
    9: (-4.171, 8.619e-02, -5.598e-02, 1.869e-02, -3.226e-03, 2.747e-04, -9.097e-06, 0.0),
    10: (0.0, -5.205e-02, -1.866e-02, 1.6e-02, -3.837e-03, 4.479e-04, -2.627e-05, 6.217e-07),
    11: (-6.111, -5.693e-02, 1.596e-02, -3.333e-03, 4.805e-04, -4.723e-05, 2.674e-06, -6.203e-08),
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
