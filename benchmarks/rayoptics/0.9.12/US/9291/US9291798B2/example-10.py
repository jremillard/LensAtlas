"""US9291798B2/example-10: miniature camera lens, 6 elements, 6.913 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.913 / 2.4
HALF_FIELD = 41.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (5.0, 1.092, (1.5438, 55.57)),
    (-12.801, 0.288, None),
    (33.017, 0.45, (1.6355, 23.91)),
    (5.658, 0.491, None),  # 5
    (7.463, 0.976, (1.5346, 56.16)),
    (12.272, 0.551, None),
    (-4.977, 1.342, (1.5346, 56.16)),
    (-1.81, 0.045, None),
    (-197.213, 0.8, (1.6142, 25.58)),  # 10
    (7.294, 0.451, None),
    (5.257, 1.15, (1.5346, 56.16)),
    (2.2, 1.0, None),
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.809, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.597e-03, -1.478e-03, 1.482e-05, -1.2e-04, 0.0, 0.0, 0.0),
    3: (0.0, -5.555e-03, -2.588e-03, -3.202e-04, 7.228e-05, 0.0, 0.0, 0.0),
    4: (0.0, 5.888e-06, -9.844e-05, -1.061e-03, 2.393e-04, 0.0, 0.0, 0.0),
    5: (0.0, -4.801e-03, 3.145e-03, -1.06e-03, 1.384e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.949e-02, 2.205e-03, -3.529e-04, 5.625e-05, 0.0, 0.0, 0.0),
    7: (0.0, -1.047e-02, -2.179e-04, 8.678e-05, -8.72e-06, 0.0, 0.0, 0.0),
    8: (0.0, -7.814e-03, 2.935e-03, -2.505e-04, 8.593e-06, 0.0, 0.0, 0.0),
    9: (-2.653, -1.277e-02, 1.553e-03, -4.834e-05, -7.511e-08, 1.099e-06, -1.634e-08, 0.0),
    10: (0.0, 1.231e-02, -2.235e-03, 1.591e-04, -9.556e-06, 2.849e-07, 0.0, 0.0),
    11: (0.0, 1.336e-03, -7.505e-04, 3.66e-05, -1.218e-06, 5.111e-08, -1.095e-09, 0.0),
    12: (0.0, -1.52e-02, 8.498e-04, -6.573e-05, 4.344e-06, -1.365e-07, 1.428e-09, 2.3e-12),
    13: (-4.743, -8.717e-03, 7.948e-04, -7.23e-05, 4.07e-06, -1.197e-07, 1.422e-09, 0.0),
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
