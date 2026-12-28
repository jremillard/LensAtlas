"""US11204485B2/embodiment-2: miniature camera lens, 6 elements, 3.945 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.945 / 2
HALF_FIELD = 37.905

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.381, None),  # 1: stop
    (1.588, 0.471, (1.5462, 55.95)),
    (1.825, 0.07, None),
    (1.432, 0.251, (1.669, 20.41)),
    (1.331, 0.187, None),  # 5
    (4.414, 0.453, (1.5462, 55.95)),
    (4.253, 0.024, None),
    (3.404, 0.334, (1.5697, 37.71)),
    (-17.85, 0.536, None),
    (9.994, 0.305, (1.5462, 55.95)),  # 10
    (-5.039, 0.879, None),
    (-3.542, 0.337, (1.5464, 56.04)),
    (3.391, 0.35, None),
    (0.0, 0.21, (1.5187, 64.17)),
    (0.0, 0.228, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.67239, -9.2134e-03, 2.5285e-02, -1.4459e-01, 3.2103e-01, -3.0422e-01, 1.6664e-01, -3.4273e-02),
    3: (-19.957, -7.7173e-02, 3.7577e-01, -4.5835e-01, 5.2998e-01, -1.3357e-01, 4.228e-01, -4.4349e-01),
    4: (-5.7272, -3.8781e-01, 7.2292e-01, -6.3322e-01, 3.0912e-01, 1.8609e-01, -3.4341e-02, -3.0766e-01),
    5: (-3.3359, -1.54e-01, 4.1651e-01, -4.7597e-01, 8.4729e-01, -1.1932e+00, 9.2736e-01, -4.9452e-01),
    6: (10.439, -2.0164e-02, -3.2083e-02, 4.8279e-01, -1.2175e+00, 1.4613e+00, -7.2907e-01, -4.986e-02),
    7: (-163.41, -4.1661e-01, 4.6931e-02, 1.7102e+00, -3.1776e+00, 2.4406e+00, -9.2079e-01, 1.4539e-01),
    8: (-30.259, -7.2537e-01, 7.9221e-01, -1.0675e-01, 3.9948e-01, -1.804e+00, 1.9244e+00, -6.3531e-01),
    9: (-689.39, -2.5363e-01, 6.2115e-02, 3.4019e-01, -5.4388e-01, 3.3729e-01, -1.6402e-02, -1.9872e-02),
    10: (-1248.3, -3.4742e-02, -1.321e-01, -5.5998e-02, 2.9478e-01, -3.0709e-01, 1.3265e-01, -1.9396e-02),
    11: (-35.031, -8.2322e-02, -1.2121e-02, -8.0248e-02, 1.2815e-01, -7.5808e-02, 1.7274e-02, -7.1987e-04),
    12: (1.6803, -3.183e-01, 1.2437e-01, 3.3355e-03, -1.4913e-02, 3.8707e-03, -5.4271e-04, -4.8131e-05),
    13: (-27.746, -2.1284e-01, 1.286e-01, -5.3715e-02, 1.521e-02, -2.7235e-03, 2.5785e-04, -9.0073e-06),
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
