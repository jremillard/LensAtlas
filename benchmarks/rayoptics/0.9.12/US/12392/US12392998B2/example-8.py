"""US12392998B2/example-8: wide-angle lens, 4 elements, 0.192 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 0.192 / 2.8
HALF_FIELD = 58.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, (1.5168, 64.2)),  # 1
    (0.0, 0.037, (1.511, 57)),
    (0.1023, 0.102, None),
    (0.1921, 0.089, (1.59, 31)),
    (-0.2114, 0.04, (1.511, 57)),  # 5
    (0.0, 0.102, (1.5168, 64.2)),
    (0.0, 0.102, (1.5168, 64.2)),  # 7: stop
    (0.0, 0.07, (1.511, 57)),
    (-0.1525, 0.009, None),
    (0.0, 0.1, (1.5168, 64.2)),  # 10
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.91221, 5.30807e+01, -1.86119e+03, -6.7815e+04, 5.22275e+06, -7.90975e+07),
    4: (-7.86472, 7.69781e+01, -5.49069e+03, 9.12301e+03, 1.44189e+07, -3.17442e+08),
    5: (-14.2474, -8.94822e+01, -1.80683e+04, 4.54821e+06, -3.29958e+08, 9.43633e+09),
    9: (0.285911, 8.39157e+01, -5.66271e+03, 1.14875e+06, -7.76388e+07, 2.37854e+09),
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
