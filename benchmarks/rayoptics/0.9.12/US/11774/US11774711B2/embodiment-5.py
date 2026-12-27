"""US11774711B2/embodiment-5: wide-angle lens, 5 elements, 2.53 mm, f/2.28. RayOptics 0.9.12.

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
EPD = 2.53 / 2.28
HALF_FIELD = 50.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.043, None),  # 1: stop
    (3.155, 0.383, (1.5445, 55.99)),
    (7.148, 0.145, None),
    (4.606, 0.429, (1.6612, 20.5)),
    (5.043, 0.244, None),  # 5
    (-6.501, 0.785, (1.5445, 55.99)),
    (-1.14, 0.03, None),
    (3.274, 0.28, (1.6612, 20.5)),
    (3.134, 0.292, None),
    (1.324, 0.326, (1.6397, 23.5)),  # 10
    (0.804, 0.569, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (18.532, -1.5648e-01, 1.48e-01, -3.8173e+00, 2.4641e+01, -8.8895e+01, 1.587e+02, -1.1588e+02, 0.0, 0.0),
    3: (8.7807, -3.4979e-01, 1.3745e-01, -1.8747e+00, 5.5951e+00, -9.8352e+00, 7.9613e+00, -1.5373e+00, 0.0, 0.0),
    4: (-32.566, -3.1119e-01, -4.0509e-01, 5.9004e-01, -4.3898e+00, 1.1523e+01, -1.4514e+01, 7.6678e+00, 0.0, 0.0),
    5: (-0.30259, -7.2077e-02, -1.741e-01, 2.7538e-01, -1.0642e+00, 2.5293e+00, -3.2084e+00, 2.0264e+00, -5.1105e-01, 0.0),
    6: (16.637, -4.5512e-03, 3.65e-01, -5.4031e-01, 4.9858e-01, -3.1169e-01, 1.2446e-01, -2.6693e-02, 0.0, 0.0),
    7: (-0.50472, -3.1207e-01, 1.7359e+00, -4.6656e+00, 8.5729e+00, -1.0671e+01, 8.9168e+00, -4.7e+00, 1.387e+00, -1.7311e-01),
    8: (-98.783, 2.5187e-01, -1.2738e-01, -4.085e-01, 8.775e-01, -8.6274e-01, 4.6922e-01, -1.3586e-01, 1.6286e-02, 0.0),
    9: (0.67487, 4.7753e-01, -1.0359e+00, 1.2634e+00, -1.0369e+00, 5.6653e-01, -2.0087e-01, 4.4131e-02, -5.4423e-03, 2.8767e-04),
    10: (-0.82749, -1.645e-02, -3.9374e-01, 4.054e-01, -2.2342e-01, 8.185e-02, -2.0533e-02, 3.3395e-03, -3.12e-04, 1.2566e-05),
    11: (-1.018, -3.7069e-01, 9.1242e-02, 3.487e-02, -4.3239e-02, 1.9394e-02, -4.8842e-03, 7.1809e-04, -5.7436e-05, 1.9283e-06),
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
