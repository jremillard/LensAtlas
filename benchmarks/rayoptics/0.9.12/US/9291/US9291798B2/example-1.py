"""US9291798B2/example-1: miniature camera lens, 6 elements, 8.881 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.881 / 2.4
HALF_FIELD = 41.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.355, None),  # 1: stop
    (4.275, 1.484, (1.5438, 55.57)),
    (-15.055, 0.04, None),
    (46.74, 0.65, (1.6142, 25.58)),
    (5.159, 0.913, None),  # 5
    (13.263, 0.909, (1.5346, 56.16)),
    (24.871, 0.751, None),
    (-5.6, 1.182, (1.5346, 56.16)),
    (-2.67, 0.07, None),
    (12.443, 1.0, (1.6142, 25.58)),  # 10
    (6.123, 1.33, None),
    (81.918, 1.325, (1.5346, 56.16)),
    (4.725, 0.6, None),
    (0.0, 0.3, (1.567, 37.8)),
    (0.0, 0.746, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.869e-04, -2.818e-04, 4.033e-05, -2.35e-05, 0.0, 0.0, 0.0),
    3: (0.0, 7.232e-03, -2.373e-03, -1.98e-04, 4.933e-05, 0.0, 0.0, 0.0),
    4: (0.0, 4.714e-03, -2.894e-04, -6.14e-04, 9.916e-05, 0.0, 0.0, 0.0),
    5: (0.0, -2.93e-03, 2.261e-03, -4.693e-04, 4.284e-05, 0.0, 0.0, 0.0),
    6: (0.0, -8.477e-03, 6.556e-04, -5.132e-05, 5.286e-06, 0.0, 0.0, 0.0),
    7: (0.0, -7.907e-03, 1.565e-04, 1.343e-06, 1.241e-06, 0.0, 0.0, 0.0),
    8: (0.0, -7.308e-03, 1.093e-03, 1.485e-05, -4.03e-06, 0.0, 0.0, 0.0),
    9: (-2.767, -7.899e-03, 6.571e-04, 3.6e-05, -1.909e-06, -1.356e-07, 5.08e-09, 0.0),
    10: (0.0, 1.061e-03, -4.49e-04, 2.227e-05, -1.009e-06, 2.131e-08, 0.0, 0.0),
    11: (0.0, -3.841e-03, -2.241e-05, 6.595e-07, 1.18e-09, -2.17e-10, 1.563e-12, 0.0),
    12: (0.0, -5.323e-03, 1.227e-04, 1.826e-06, -7.68e-08, 6.37e-10, -4.811e-12, 8.557e-14),
    13: (-8.787, -3.454e-03, 7.714e-05, -2.206e-06, 4.482e-08, -4.674e-10, 2.973e-12, 0.0),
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
