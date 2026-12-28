"""US12360344B2/table-11: wide-angle lens, 7 elements, 5.801 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.801 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 53.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.3056, 2.0, (1.77, 49.61)),  # 1
    (7.1466, 7.0799, None),
    (-6.4883, 5.0, (1.59, 61.16)),
    (-8.0322, 5.2905, None),
    (12.7549, 2.7799, (1.62, 63.41)),  # 5
    (-119.8258, 4.3579, None),
    (0.0, 1.1074, None),  # 7: stop
    (12.3068, 2.0953, (1.59, 61.16)),
    (-40.3547, 1.1414, None),
    (-46.1894, 1.2, (1.76, 27.55)),  # 10
    (5.7421, 3.1066, (1.57, 56.06)),
    (-21.4927, 1.5, None),
    (63.2651, 5.1696, (1.59, 61.16)),
    (67.88, 0.3259, None),
    (0.0, 1.046, (1.52, 64.21)),  # 15
    (0.0, 1.5233, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.208, 3e-04, 3.16e-06, 3.65e-09, 2.2e-09, -2.93e-11, 3.31e-13),
    4: (-0.194, 1.63e-04, 2.36e-06, -3.52e-08, 1.53e-09, -2.58e-11, 1.42e-13),
    8: (-6.24, 4.16e-04, -3.03e-05, 1.06e-06, -9.27e-08, 2e-10, 2.67e-13),
    9: (32.9, 7.55e-05, -2.23e-05, -1.31e-07, -4.52e-08, 3.6e-10, -2.62e-12),
    13: (-110.0, -6.72e-04, -3.82e-05, 6.16e-07, -7.82e-08, 6.24e-10, 1.33e-12),
    14: (98.5, -9.07e-04, -3.36e-05, 3.26e-07, 1.14e-08, -1.89e-10, 5.37e-14),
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
