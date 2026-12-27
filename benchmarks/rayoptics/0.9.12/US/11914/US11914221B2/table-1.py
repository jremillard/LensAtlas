"""US11914221B2/table-1: miniature camera lens, 5 elements, 3.396 mm, f/2.03. RayOptics 0.9.12.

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
EPD = 3.396 / 2.03
HALF_FIELD = 39.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.297, None),  # 1: stop
    (1.218, 0.541, (1.5444, 55.82)),
    (5.651, 0.079, None),
    (28.003, 0.23, (1.661, 20.53)),
    (3.71, 0.287, None),  # 5
    (12.398, 0.26, (1.661, 20.53)),
    (10.997, 0.455, None),
    (-30.924, 0.555, (1.5346, 55.69)),
    (-1.245, 0.299, None),
    (-4.091, 0.299, (1.5346, 55.69)),  # 10
    (1.367, 0.324, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.17394, -7.9282e-02, 9.1224e-01, -7.267e+00, 3.4339e+01, -1.0273e+02, 1.9486e+02, -2.2732e+02, 1.4856e+02, -4.1733e+01),
    3: (0.57525, -1.5979e-01, 6.9004e-01, -6.2876e+00, 3.8601e+01, -1.3765e+02, 2.9258e+02, -3.6759e+02, 2.5032e+02, -7.0586e+01),
    4: (-445.94, -1.5083e-01, 4.9319e-01, -7.1813e-01, 5.2452e+00, -2.5828e+01, 6.7308e+01, -9.9385e+01, 7.828e+01, -2.513e+01),
    5: (19.137, -8.8365e-02, 1.6803e-01, 2.5266e+00, -1.5572e+01, 5.4127e+01, -1.1756e+02, 1.5333e+02, -1.0746e+02, 3.074e+01),
    6: (148.56, -3.1804e-01, -9.8868e-02, 2.7055e-01, -5.3787e-01, 9.5345e+00, -5.1219e+01, 1.181e+02, -1.2555e+02, 5.0055e+01),
    7: (73.17, -1.9568e-01, -6.7419e-01, 3.9313e+00, -1.3356e+01, 2.9655e+01, -4.2847e+01, 3.9223e+01, -2.0556e+01, 4.6572e+00),
    8: (221.21, 7.3745e-02, -3.2505e-01, 4.9286e-01, -4.5322e-01, 2.2744e-01, -5.2207e-02, 7.6202e-04, 1.7572e-03, -2.1925e-04),
    9: (-1.2076, 2.8008e-01, -4.1597e-01, 2.6304e-01, 2.0292e-01, -4.118e-01, 2.6605e-01, -8.7292e-02, 1.4695e-02, -1.0082e-03),
    10: (-7.4069, -1.7169e-01, -1.9499e-01, 4.8369e-01, -3.7199e-01, 1.5422e-01, -3.8277e-02, 5.7044e-03, -4.7178e-04, 1.6655e-05),
    11: (-7.8475, -2.1786e-01, 1.5509e-01, -7.6352e-02, 2.5941e-02, -6.1259e-03, 9.6114e-04, -9.301e-05, 4.9702e-06, -1.1179e-07),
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
