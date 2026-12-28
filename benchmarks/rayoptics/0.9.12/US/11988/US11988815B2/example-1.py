"""US11988815B2/example-1: wide-angle lens, 5 elements, 2.88 mm, f/2. RayOptics 0.9.12.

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
EPD = 2.88 / 2
HALF_FIELD = 48.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.067, None),  # 1: stop
    (2.0052, 0.4422, (1.535, 55.69)),
    (9.0704, 0.2769, None),
    (-100.0, 0.471, (1.535, 55.69)),
    (-3.7276, 0.2441, None),  # 5
    (-1.5422, 0.2776, (1.671, 19.24)),
    (-4.8054, 0.0712, None),
    (42.2461, 0.5838, (1.544, 55.93)),
    (-1.8722, 0.05, None),
    (0.0, 0.323, (1.671, 19.24)),  # 10
    (0.0, 0.1156, None),
    (0.8958, 0.42, (1.614, 25.59)),
    (0.6663, 0.5738, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.4226, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.69516, -8.501599e-02, 5.188456e-01, -7.567014e+00, 4.840881e+01, -1.761968e+02, 3.679086e+02, -4.163666e+02, 2.064688e+02, -1.350499e+01),
    3: (0.0, -1.019563e-01, 1.473503e-01, -3.157989e+00, 2.158194e+01, -8.744706e+01, 2.091941e+02, -2.936265e+02, 2.23932e+02, -7.177253e+01),
    4: (0.0, -2.257212e-01, 1.293837e+00, -8.847578e+00, 3.156697e+01, -6.792929e+01, 8.512469e+01, -5.950615e+01, 2.175801e+01, -3.891827e+00),
    5: (0.0, -5.769452e-02, -1.349223e+00, 1.070888e+01, -4.590306e+01, 1.157749e+02, -1.801261e+02, 1.693321e+02, -8.757393e+01, 1.899342e+01),
    6: (0.0, -3.201247e-01, -3.6066e-01, 5.803903e+00, -2.303044e+01, 5.11444e+01, -7.091794e+01, 6.193199e+01, -3.102811e+01, 6.707396e+00),
    7: (0.0, -4.654746e-02, -5.77431e-01, 1.761854e+00, -3.808427e+00, 5.531272e+00, -5.003678e+00, 2.765122e+00, -8.642935e-01, 1.1755e-01),
    8: (0.0, 4.140514e-01, -7.171448e-01, 8.511346e-01, -8.445475e-01, 5.938949e-01, -2.650621e-01, 7.011443e-02, -9.885222e-03, 5.606143e-04),
    9: (0.0, 3.343397e-01, 5.174053e-02, -3.248889e-01, 2.163786e-01, -3.930408e-02, -1.709261e-02, 1.057476e-02, -2.205272e-03, 1.738315e-04),
    10: (-1.08695, 5.460904e-01, -7.590184e-01, 6.384183e-01, -3.957121e-01, 1.751001e-01, -5.133532e-02, 9.168987e-03, -8.849758e-04, 3.478573e-05),
    11: (0.0, 3.827443e-01, -4.283287e-01, 2.446807e-01, -9.411352e-02, 2.758204e-02, -6.337035e-03, 1.025913e-03, -9.730627e-05, 3.933122e-06),
    12: (-1.877128, -2.351542e-01, 2.60393e-03, 1.124257e-01, -1.0686e-01, 5.05565e-02, -1.350032e-02, 2.060069e-03, -1.678548e-04, 5.674199e-06),
    13: (-2.234788, -2.250199e-01, 1.332332e-01, -5.318535e-02, 1.341098e-02, -2.112374e-03, 2.098799e-04, -1.322501e-05, 5.047678e-07, -9.076651e-09),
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
