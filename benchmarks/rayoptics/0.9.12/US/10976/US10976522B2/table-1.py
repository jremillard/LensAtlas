"""US10976522B2/table-1: wide-angle lens, 6 elements, 9 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 9 / 2.8
HALF_FIELD = 47.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.017, 6.352, (1.55332, 71.7)),  # 1
    (4.095, 2.443, None),
    (42.909, 2.404, (1.82115, 24.1)),
    (14.557, 3.942, None),
    (0.0, 0.249, None),  # 5: stop
    (5.929, 1.933, (1.55332, 71.7)),
    (-7.857, 0.1, None),
    (21.132, 1.617, (1.55032, 75.5)),
    (-21.132, 0.7, (1.80809, 22.8)),
    (11.655, 0.198, None),  # 10
    (8.911, 2.561, (1.55332, 71.7)),
    (-7.592, 2.055, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, 1.936e-04, -6.81542e-05, 0.0, 5.13027e-06, 0.0, -1.478e-06, 0.0, 5.92027e-08, 0.0, -1.1238e-09, 0.0, 8.53266e-12, 0.0, 1.23881e-14, 0.0, -3.3893e-16),
    2: (-1.0, 6.09363e-04, -9.79823e-04, 0.0, -6.34016e-05, 0.0, -1.86492e-06, 0.0, 3.90749e-06, 0.0, -3.57191e-07, 0.0, 9.14e-09, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 3.83492e-03, 0.0, -2.14977e-04, 0.0, 2.79634e-05, 0.0, -2.90421e-06, 0.0, 9.53234e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 4.39856e-03, 0.0, -3.47793e-04, 0.0, -2.93019e-05, 0.0, 4.19167e-06, 0.0, -1.1539e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -8.4532e-04, 0.0, 1.24536e-04, 0.0, -3.08837e-04, 0.0, 1.07146e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, 2.79929e-03, 0.0, 3.5816e-04, 0.0, -2.00831e-04, 0.0, 2.68127e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 1.23207e-03, 0.0, 3.48541e-04, 0.0, -1.14214e-04, 0.0, 1.1331e-05, 0.0, -4.14528e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -1.44702e-02, 0.0, 3.25047e-03, 0.0, -3.76196e-04, 0.0, 2.23555e-05, 0.0, -5.47296e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
