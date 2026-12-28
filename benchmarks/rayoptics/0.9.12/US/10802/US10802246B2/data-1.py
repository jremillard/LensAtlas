"""US10802246B2/data-1: camera lens, 11 elements, 36 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 36 / 1.85
HALF_FIELD = 31.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (800.0, 1.0, (1.8081, 22.8)),  # 1
    (33.296, 1.92, None),
    (103.801, 3.11, (2.001, 29.1)),
    (-86.901, 4.09, None),
    (-47.674, 1.3, (1.51742, 52.4)),  # 5
    (17.367, 5.73, (1.90043, 37.4)),
    (777.674, 3.72, None),
    (0.0, 3.62, None),  # 8: stop
    (64.497, 2.12, (1.6968, 55.5)),
    (-262.934, 3.56, None),  # 10
    (-35.963, 1.3, (1.58313, 59.4)),
    (-93.55, 0.13, None),
    (-84.988, 6.26, (1.883, 40.8)),
    (-12.701, 1.0, (1.85478, 24.8)),
    (135.0, 5.27, None),  # 15
    (800.0, 7.35, (1.90043, 37.4)),
    (-28.799, 0.95, None),
    (-109.518, 2.86, (1.6968, 55.5)),
    (-53.092, 11.79, None),
    (-29.766, 1.7, (1.5927, 35.3)),  # 20
    (-114.3, 11.669758, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.61997e-05, -9.22837e-08, -4.60687e-10, 1.65555e-13),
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
