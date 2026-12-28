"""US10379325B2/example-3: camera lens, 12 elements, 48.5 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 48.5 / 1.25
HALF_FIELD = 24.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (144.139, 3.0, (1.58313, 59.38)),  # 1
    (42.089, 19.77, None),
    (-53.697, 1.7, (1.68118, 33.06)),
    (174.909, 1.32, None),
    (335.601, 9.54, (1.95375, 32.32)),  # 5
    (-77.157, 0.15, None),
    (54.381, 14.83, (1.497, 81.54)),
    (-98.194, 1.7, (1.6531, 35.34)),
    (-309.433, 9.28, None),
    (38.536, 11.38, (1.85135, 40.1)),  # 10
    (757.224, 2.94, None),
    (342.647, 2.0, (1.70771, 31.16)),
    (27.587, 8.58, None),
    (0.0, 7.11, None),  # 14: stop
    (-30.487, 1.2, (1.66565, 35.64)),  # 15
    (45.98, 8.79, (1.85135, 40.1)),
    (-51.66, 0.15, None),
    (-86.775, 6.25, (1.76385, 48.51)),
    (-30.573, 1.2, (1.72959, 32.26)),
    (-150.044, 0.15, None),  # 20
    (166.556, 7.96, (1.59522, 67.74)),
    (-41.572, 38.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -4.96594e-07, -1.20686e-09, 2.28496e-12, -3.08411e-15, 1.37932e-18),
    10: (0.0, 2.32465e-07, -3.19874e-11, 1.12169e-12, -1.72974e-15, 2.47313e-18),
    11: (0.0, 1.6273e-06, -1.56297e-09, 2.66301e-12, -2.32843e-15, 8.02932e-19),
    17: (0.0, 4.94122e-06, 5.30617e-09, -8.3019e-12, 2.55435e-14, -1.88171e-17),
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
