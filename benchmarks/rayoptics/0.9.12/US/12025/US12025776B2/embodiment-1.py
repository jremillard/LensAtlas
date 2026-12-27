"""US12025776B2/embodiment-1: miniature camera lens, 5 elements, 3.596 mm, f/2.05. RayOptics
0.9.12.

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
EPD = 3.596 / 2.05
HALF_FIELD = 38.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.296, None),  # 1: stop
    (1.335, 0.621, (1.5439, 55.95)),
    (19.942, 0.04, None),
    (25.84, 0.242, (1.6504, 21.51)),
    (3.23, 0.355, None),  # 5
    (76.313, 0.3, (1.6504, 21.51)),
    (39.087, 0.258, None),
    (-3.032, 0.535, (1.5439, 55.95)),
    (-1.52, 0.167, None),
    (2.926, 0.637, (1.5348, 56)),  # 10
    (1.126, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.28757, -4.0078e-02, 2.4497e-01, -1.215e+00, 3.2613e+00, -5.0375e+00, 4.1214e+00, -1.4138e+00),
    3: (-57.005, -6.9638e-02, 1.8974e-01, -1.3682e-01, -2.2126e-01, 3.4524e-01, -1.401e-01, -4.3941e-02),
    4: (83.304, -8.1533e-02, 3.3105e-01, -3.3221e-01, -2.3179e-01, 1.0643e+00, -1.2359e+00, 5.3486e-01),
    5: (7.0, -1.6474e-02, -1.4336e-02, 1.1425e+00, -4.8978e+00, 1.0742e+01, -1.1933e+01, 5.4588e+00),
    6: (-99.0, -1.4717e-01, -2.6788e-01, 2.3204e-02, 2.6204e+00, -8.1612e+00, 1.0427e+01, -4.9323e+00),
    7: (-97.843, -2.688e-03, -6.3752e-01, 1.479e+00, -2.1592e+00, 1.839e+00, -7.117e-01, 8.9038e-02),
    8: (-91.231, -1.3193e-02, -3.0771e-02, 1.5619e-03, -9.4375e-03, 1.7109e-02, -5.0512e-03, 7.5525e-06),
    9: (-2.3042, 2.5491e-03, -8.704e-02, 2.8317e-01, -2.5002e-01, 1.0254e-01, -2.0574e-02, 1.6151e-03),
    10: (-24.247, -3.9309e-01, 3.1114e-01, -1.3804e-01, 4.1201e-02, -8.2034e-03, 9.7082e-04, -5.0843e-05),
    11: (-5.8675, -1.7198e-01, 1.1449e-01, -5.4733e-02, 1.6869e-02, -3.2411e-03, 3.4613e-04, -1.5367e-05),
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
