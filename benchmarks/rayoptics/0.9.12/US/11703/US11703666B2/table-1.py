"""US11703666B2/table-1: wide-angle lens, 6 elements, 5.33 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.33 / 1.6
HALF_FIELD = 59.19

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.632, 1.0, (1.8478, 40.12)),  # 1
    (3.634, 2.662, None),
    (-14.9, 4.64, (1.7521, 25.05)),
    (-9.73, 0.15, None),
    (0.0, 3.044, None),  # 5: stop
    (21.297, 3.22, (1.5925, 66.92)),
    (-7.662, 0.15, None),
    (40.75, 3.04, (1.603, 65.46)),
    (-8.4, 0.7, (1.7618, 26.61)),
    (15.53, 0.15, None),  # 10
    (12.05, 3.14, (1.618, 63.41)),
    (-36.5, 1.9, None),
    (0.0, 0.9, (1.5163, 64.15)),
    (0.0, 5.303, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.21882, -2.3791e-03, 1.0054e-04, -3.9881e-06, 7.4205e-08),
    2: (-1.0526, -5.8081e-04, 2.2769e-04, -1.3098e-05, 4.9203e-07),
    6: (0.0, -9.2597e-05, -8.172e-06, 5.5678e-07, -1.7474e-08),
    7: (0.0, 3.0574e-04, -5.8183e-06, 4.9641e-07, -1.3388e-08),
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
