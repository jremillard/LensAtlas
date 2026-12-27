"""US11803032B2/embodiment-4: miniature camera lens, 5 elements, 3.242 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 3.242 / 2.5
HALF_FIELD = 41.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.055, None),  # 1: stop
    (1.977, 1.1, (1.5444, 55.82)),
    (-10.39, 0.199, None),
    (-13.767, 0.2, (1.67, 19.39)),
    (-9.186, 0.274, None),  # 5
    (-0.803, 0.213, (1.67, 19.39)),
    (-1.246, 0.056, None),
    (2.167, 0.824, (1.5444, 55.82)),
    (-2.156, 0.239, None),
    (-20.998, 0.374, (1.5346, 55.69)),  # 10
    (1.113, 0.364, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.334, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-11.412, 1.2776e-01, 4.2378e-01, -7.7861e+00, 6.0831e+01, -2.9225e+02, 8.8302e+02, -1.6314e+03, 1.6822e+03, -7.416e+02),
    3: (-30.357, -2.062e-01, -2.6937e-01, 9.6381e-01, -2.6268e+00, 6.4276e+00, -9.0273e+00, 5.139e+00, 1.923e+00, -2.9691e+00),
    4: (99.0, -2.3784e-01, -2.8616e-01, -1.6151e+00, 6.0403e+00, 2.5534e+00, -3.3604e+01, 5.915e+01, -4.6741e+01, 1.461e+01),
    5: (83.373, 9.2391e-02, 2.2307e-01, -3.935e+00, 1.4042e+01, -2.6774e+01, 3.4505e+01, -3.3005e+01, 2.1235e+01, -6.5819e+00),
    6: (-7.6652, -2.1098e-01, 4.5074e+00, -2.495e+01, 8.2841e+01, -1.8335e+02, 2.7012e+02, -2.5427e+02, 1.3839e+02, -3.3344e+01),
    7: (-10.275, 1.6559e-01, 3.0367e-01, -3.9888e+00, 1.3211e+01, -2.4438e+01, 2.776e+01, -1.9054e+01, 7.147e+00, -1.0973e+00),
    8: (-11.055, 4.5798e-02, -3.5248e-01, 7.7282e-01, -1.1487e+00, 1.1732e+00, -8.3154e-01, 3.896e-01, -1.0783e-01, 1.3197e-02),
    9: (-0.080762, 2.492e-01, -3.3085e-01, 3.6641e-01, -2.4726e-01, 9.3807e-02, -1.6954e-02, 6.8592e-05, 4.4427e-04, -4.7961e-05),
    10: (98.891, -1.9598e-01, -1.9667e-01, 5.3123e-01, -4.8952e-01, 2.5879e-01, -8.4124e-02, 1.6528e-02, -1.7986e-03, 8.321e-05),
    11: (-4.3384, -2.3581e-01, 1.8902e-01, -1.0279e-01, 3.8641e-02, -1.0212e-02, 1.8489e-03, -2.1673e-04, 1.4796e-05, -4.4822e-07),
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
