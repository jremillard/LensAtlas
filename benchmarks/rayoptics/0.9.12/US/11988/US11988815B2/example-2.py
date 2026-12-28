"""US11988815B2/example-2: wide-angle lens, 5 elements, 2.89 mm, f/2. RayOptics 0.9.12.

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
EPD = 2.89 / 2
HALF_FIELD = 48.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.067, None),  # 1: stop
    (2.039, 0.4449, (1.535, 55.69)),
    (10.4362, 0.2736, None),
    (-100.0, 0.4704, (1.535, 55.69)),
    (-3.7545, 0.2345, None),  # 5
    (-1.5438, 0.2577, (1.671, 19.24)),
    (-4.2308, 0.0736, None),
    (76.3714, 0.568, (1.544, 55.93)),
    (-1.8656, 0.0651, None),
    (0.0, 0.323, (1.671, 19.24)),  # 10
    (0.0, 0.1156, None),
    (0.9533, 0.42, (1.614, 25.59)),
    (0.6908, 0.5612, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.4229, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.552788, -8.288541e-02, 5.025854e-01, -7.53917e+00, 4.83884e+01, -1.761689e+02, 3.679086e+02, -4.163666e+02, 2.064688e+02, -1.350499e+01),
    3: (0.0, -1.108184e-01, 1.406017e-01, -3.125169e+00, 2.155673e+01, -8.739839e+01, 2.091941e+02, -2.936265e+02, 2.23932e+02, -7.177253e+01),
    4: (0.0, -2.260006e-01, 1.302999e+00, -8.901926e+00, 3.172768e+01, -6.79186e+01, 8.50458e+01, -5.950615e+01, 2.175801e+01, -3.891827e+00),
    5: (0.0, -6.281862e-02, -1.366884e+00, 1.072936e+01, -4.588612e+01, 1.157633e+02, -1.801489e+02, 1.693073e+02, -8.753616e+01, 1.899342e+01),
    6: (0.0, -3.192172e-01, -8.476567e-01, 9.920121e+00, -3.989589e+01, 9.15175e+01, -1.295555e+02, 1.127278e+02, -5.519686e+01, 1.158118e+01),
    7: (0.0, -6.888263e-02, -6.696498e-01, 2.708282e+00, -6.87661e+00, 1.091617e+01, -1.05037e+01, 6.031197e+00, -1.911708e+00, 2.582543e-01),
    8: (0.0, 4.425412e-01, -7.232898e-01, 7.53262e-01, -6.628242e-01, 4.19415e-01, -1.574341e-01, 2.742782e-02, -1.780603e-04, -3.850383e-04),
    9: (0.0, 4.725169e-01, -2.200704e-01, -1.914584e-02, -1.135392e-02, 7.435447e-02, -5.349803e-02, 1.746792e-02, -2.859564e-03, 1.932069e-04),
    10: (-1.08695, 5.930641e-01, -9.157698e-01, 8.492741e-01, -5.627053e-01, 2.594462e-01, -7.869002e-02, 1.466974e-02, -1.506948e-03, 6.488019e-05),
    11: (0.0, 4.109461e-01, -5.088428e-01, 3.356287e-01, -1.560391e-01, 5.463741e-02, -1.387009e-02, 2.310107e-03, -2.188978e-04, 8.811565e-06),
    12: (-1.95556, -1.971001e-01, -6.226603e-02, 2.024619e-01, -1.79105e-01, 8.347312e-02, -2.232885e-02, 3.447497e-03, -2.86258e-04, 9.913717e-06),
    13: (-2.231695, -2.350097e-01, 1.504123e-01, -6.504672e-02, 1.819287e-02, -3.377621e-03, 4.302682e-04, -3.730003e-05, 1.989425e-06, -4.831976e-08),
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
