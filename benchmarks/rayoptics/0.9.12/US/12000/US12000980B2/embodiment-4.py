"""US12000980B2/embodiment-4: miniature camera lens, 6 elements, 2.9 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 2.9 / 2.25
HALF_FIELD = 43.97

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.007, 0.393, (1.544, 56.08)),
    (3.417, 0.04, None),
    (14.871, 0.191, (1.6913, 19.24)),
    (4.1, 0.152, None),  # 5
    (24.178, 0.222, (1.6173, 26.22)),
    (-22.722, 0.219, None),
    (214.806, 0.217, (1.6497, 21.45)),
    (6.119, 0.327, None),
    (3.024, 0.454, (1.544, 56.06)),  # 10
    (-4.802, 0.429, None),
    (-1.591, 0.268, (1.5352, 56.11)),
    (13.714, 0.1, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.258, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.1778, 1.3212e-01, 1.8036e-01, -1.6581e+00, 1.1346e+01, -5.3278e+01, 1.5497e+02, -2.7572e+02, 2.5514e+02, -9.095e+01),
    3: (4.5589, -2.415e-01, -1.0374e-01, -9.7797e-01, 1.9499e+01, -1.1991e+02, 3.8019e+02, -6.3735e+02, 5.1539e+02, -1.5725e+02),
    4: (369.39, -1.2887e-01, 3.3354e-01, -3.1885e-01, 1.4004e+01, -1.0052e+02, 3.4709e+02, -6.0561e+02, 5.2803e+02, -2.0626e+02),
    5: (-46.702, 1.7678e-01, 9.1056e-01, -8.216e+00, 9.4207e+01, -6.4471e+02, 2.7039e+03, -6.7861e+03, 9.4134e+03, -5.452e+03),
    6: (1500.0, -2.4956e-01, 9.937e-01, -1.3284e+01, 1.1104e+02, -6.5801e+02, 2.5696e+03, -6.2386e+03, 8.396e+03, -4.6265e+03),
    7: (-643.42, -3.0306e-01, 6.2001e-01, -1.9586e-01, -4.0349e+01, 3.3192e+02, -1.3773e+03, 3.2435e+03, -4.1392e+03, 2.249e+03),
    8: (81368.0, -7.9914e-01, 2.5968e+00, -9.1087e+00, 6.8869e+00, 7.9361e+01, -3.8776e+02, 8.315e+02, -9.0324e+02, 3.9894e+02),
    9: (-493.25, -6.0602e-01, 1.829e+00, -5.6929e+00, 1.2635e+01, -1.9059e+01, 1.8761e+01, -1.1232e+01, 3.6421e+00, -4.8555e-01),
    10: (-23.323, -4.5938e-01, 9.5109e-01, -1.7423e+00, 2.3323e+00, -2.2277e+00, 1.3775e+00, -5.0582e-01, 9.9519e-02, -8.0685e-03),
    11: (5.7181, -4.3222e-01, 7.703e-01, -1.0792e+00, 1.3781e+00, -1.3266e+00, 8.1231e-01, -2.9247e-01, 5.6392e-02, -4.4878e-03),
    12: (-1.6487, -6.2553e-01, 1.0292e+00, -8.8011e-01, 4.8537e-01, -1.7774e-01, 4.281e-02, -6.5173e-03, 5.6917e-04, -2.1766e-05),
    13: (-28.128, -1.1771e-01, 1.0627e-01, -7.8289e-02, 4.1497e-02, -1.7211e-02, 5.316e-03, -1.0955e-03, 1.2923e-04, -6.4455e-06),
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
