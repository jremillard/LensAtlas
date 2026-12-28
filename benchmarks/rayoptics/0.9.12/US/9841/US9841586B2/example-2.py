"""US9841586B2/example-2: camera lens, 7 elements, 24.217 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 24.217 / 1.76
HALF_FIELD = 24.3618

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.0272, 4.878, (1.90366, 31.3)),  # 1
    (94.7972, 3.1749, None),
    (55.6591, 1.2, (1.497, 81.6)),
    (8.9143, 8.548, None),
    (0.0, 5.7668, None),  # 5: stop
    (-14.4347, 1.0, (1.75211, 25)),
    (41.973, 4.8252, (1.7725, 49.6)),
    (-16.8933, 0.15, None),
    (22.0096, 9.0332, (1.52996, 55.8)),
    (-15.8113, 1.9, None),  # 10
    (-86.9592, 1.4, (1.6355, 23.9)),
    (17.632, 6.3016, None),
    (25.9364, 5.1822, (1.94595, 18)),
    (220.0889, 11.43, None),
    (0.0, 4.2, (1.5168, 64.2)),  # 15
    (0.0, 1.01429, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -2.86768e-05, -5.27238e-08, 5.67553e-11, -2.80993e-12, 0.0),
    10: (0.0, 6.69403e-05, -5.91281e-08, 0.0, 0.0, 0.0),
    11: (0.00000000000000228019, 5.73625e-06, 6.21066e-07, -7.51177e-09, 2.85176e-11, 2.28019e-15),
    12: (0.726541, -2.96497e-05, 6.16921e-07, -7.30393e-09, 1.96498e-11, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
