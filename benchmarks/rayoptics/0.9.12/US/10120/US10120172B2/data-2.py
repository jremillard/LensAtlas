"""US10120172B2/data-2: camera lens, 9 elements, 39 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 39 / 3.6
HALF_FIELD = 19.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.682, 2.75, (1.85478, 24.8)),  # 1
    (117.687, 0.8, (1.497, 81.5)),
    (8.41, 6.29, None),
    (-72.828, 1.85, (1.7725, 49.6)),
    (-29.29, 4.13, None),  # 5
    (-13.251, 0.8, (1.78472, 25.7)),
    (202.287, 4.04, (1.59522, 67.7)),
    (-14.603, 0.15, None),
    (43.892, 4.62, (1.58313, 59.4)),
    (-15.067, 0.5, None),  # 10
    (0.0, 2.03, None),  # 11: stop
    (-558.242, 1.31, (1.95906, 17.5)),
    (-47.028, 0.55, (1.801, 35)),
    (19.493, 10.16, None),
    (0.0, 15.17, None),  # 15
    (674.652, 4.9, (1.62299, 58.2)),
    (-32.728, 34.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.74861e-05, -8.78159e-08, 0.0, 0.0),
    10: (0.0, 2.05951e-05, -8.41224e-08, 6.16965e-10, -3.37403e-12),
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
