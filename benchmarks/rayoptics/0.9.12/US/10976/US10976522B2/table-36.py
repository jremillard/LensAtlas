"""US10976522B2/table-36: wide-angle lens, 5 elements, 8 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 8 / 2.81
HALF_FIELD = 47.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.271, 2.94, (1.55332, 71.7)),  # 1
    (5.286, 2.873, None),
    (17.931, 4.159, (1.68893, 31.2)),
    (5.419, 4.698, None),
    (0.0, 0.104, None),  # 5: stop
    (6.102, 2.602, (1.55332, 71.7)),
    (-4.635, 1.136, None),
    (27.809, 0.7, (1.80809, 22.8)),
    (6.028, 0.165, None),
    (7.994, 2.338, (1.55332, 71.7)),  # 10
    (-9.188, 2.328, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, -2.64797e-03, 6.31639e-04, 0.0, -6.7079e-06, 0.0, -1.86775e-06, 0.0, 8.16489e-08, 0.0, -1.64775e-09, 0.0, 1.12765e-11, 0.0, 1.07069e-13, 0.0, -1.44916e-15),
    2: (-1.0, -4.95585e-03, 1.83934e-03, 0.0, 7.81713e-05, 0.0, -1.58449e-05, 0.0, 1.39356e-06, 0.0, -5.28451e-08, 0.0, 7.06666e-10, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 2.14392e-03, 0.0, -3.3426e-05, 0.0, -4.55573e-07, 0.0, 1.59491e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 1.5332e-03, 0.0, -4.69685e-04, 0.0, 3.39062e-05, 0.0, -7.69176e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -3.55892e-03, 0.0, 5.13818e-05, 0.0, -1.10728e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, 2.91219e-03, 0.0, -3.63311e-05, 0.0, -6.0434e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, -8.35728e-05, 0.0, 1.01615e-03, 0.0, -2.91007e-04, 0.0, 3.73162e-05, 0.0, -1.94978e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -1.66114e-02, 0.0, 3.83103e-03, 0.0, -5.59721e-04, 0.0, 4.75497e-05, 0.0, -1.73329e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
