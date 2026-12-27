"""US11215791B2/example-1: wide-angle lens, 6 elements, 2.75 mm, f/2. RayOptics 0.9.12.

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
EPD = 2.75 / 2
HALF_FIELD = 57.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.4, (1.535, 55.66)),  # 1
    (15.0295, 0.62, None),
    (0.0, 0.059, None),  # 3: stop
    (4.1861, 0.28, (1.661, 20.37)),
    (3.4346, 0.103, None),  # 5
    (12.3073, 0.689, (1.535, 55.66)),
    (-1.844, 0.03, None),
    (2.676, 0.31, (1.661, 20.37)),
    (1.9727, 0.421, None),
    (-2.9524, 1.06, (1.535, 55.66)),  # 10
    (-0.9021, 0.03, None),
    (1.9234, 0.553, (1.661, 20.37)),
    (0.7731, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.6298, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.35737e-02, -2.594671e-02, 4.489945e-03, 1.913308e-03, -1.440696e-03, 1.501645e-04, 0.0, 0.0, 0.0),
    2: (0.0, 1.237257e-01, -2.598836e-02, -8.133517e-02, 1.554642e-01, -1.316414e-01, 4.922765e-02, -6.708911e-03, 0.0, 0.0),
    4: (0.0, -4.935495e-02, -1.998386e-01, 8.943075e-01, -3.079636e+00, 4.915424e+00, -3.187398e+00, 0.0, 0.0, 0.0),
    5: (0.0, -4.464272e-02, -9.128122e-02, -3.860778e-02, 4.850201e-01, -1.099943e+00, 1.065826e+00, -4.104995e-01, 0.0, 0.0),
    6: (0.0, -2.150324e-02, -8.573483e-02, 2.703039e-02, 1.713309e-01, -1.484078e-01, 4.029486e-02, 0.0, 0.0, 0.0),
    7: (0.02568422, -5.387642e-02, 2.211722e-03, 2.179378e-02, -5.506861e-02, 3.295247e-02, 7.446718e-02, -1.093188e-01, 4.58821e-02, 0.0),
    8: (0.0, -9.561561e-02, -2.667437e-02, 5.408076e-02, -2.716293e-02, 2.71559e-02, -3.546566e-02, 1.994145e-02, -4.069766e-03, 0.0),
    9: (0.0, -5.987173e-02, -7.594899e-02, 9.030233e-02, -3.901375e-02, -4.326612e-04, 6.399826e-03, -2.245746e-03, 2.541155e-04, 0.0),
    10: (0.0, 1.138308e-01, -8.437151e-02, 6.025745e-02, -2.207954e-02, 4.57258e-03, -7.470843e-04, 1.089599e-04, -7.993645e-06, 0.0),
    11: (-3.369252, -2.355269e-02, -6.699828e-02, 1.176135e-01, -1.082057e-01, 6.298271e-02, -2.154825e-02, 4.182313e-03, -4.282891e-04, 1.803475e-05),
    12: (-0.4386554, -1.396888e-01, 3.639098e-02, -1.836259e-02, 8.503674e-03, -2.67059e-03, 5.334063e-04, -7.199553e-05, 6.925251e-06, -3.559254e-07),
    13: (-4.402879, -2.540104e-02, -1.350923e-02, 1.282827e-02, -5.710377e-03, 1.591401e-03, -2.871474e-04, 3.236807e-05, -2.068651e-06, 5.727447e-08),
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
