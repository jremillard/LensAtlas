"""US8587880B2/example-4: camera lens, 8 elements, 23.12 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 23.12 / 2.05
HALF_FIELD = 31.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.67, 0.91, (1.84666, 23.8)),  # 1
    (8.82, 2.51, (1.883, 40.8)),
    (21.86, 0.9, None),
    (0.0, 2.45, None),  # 4: stop
    (-21.2, 1.7, (1.83481, 42.7)),  # 5
    (-11.63, 0.22, None),
    (-10.08, 0.91, (1.5927, 35.3)),
    (10.9, 5.52, (1.883, 40.8)),
    (-15.91, 0.5, None),
    (58.91, 2.5, (1.6935, 53.2)),  # 10
    (12.62, 4.36, None),
    (-12.5, 1.1, (1.92286, 18.9)),
    (-22.72, 0.2, None),
    (71.98, 4.09, (1.883, 40.8)),
    (-46.8, 2.8, None),  # 15
    (0.0, 2.33, (1.5168, 64.2)),
    (0.0, 0.713224, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, -5.7845399e-04, -3.1114502e-04, -1.3052687e-04, 2.4222186e-05, -1.5361505e-06, -6.3113952e-08, 1.4739312e-09, 9.4475152e-10, 1.3608174e-10, 7.1522887e-12, -1.1244077e-12, -3.2802709e-13, -4.805284e-14, -4.1625587e-15, -5.2638979e-17, 9.2147146e-17, 2.4137337e-17, -9.5124792e-19),
    11: (-1.0, -1.5775636e-03, 1.4693119e-03, -1.5715255e-03, 6.9870641e-04, -1.7543789e-04, 2.2915458e-05, -1.2505665e-06, 1.7587861e-07, -6.3133824e-08, 5.2081152e-09, 6.6806378e-10, -9.4587663e-11, -3.2257234e-12, 5.9830787e-13, 2.3276506e-14, -1.1841488e-15, -3.5027018e-16, 1.8859958e-17),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
