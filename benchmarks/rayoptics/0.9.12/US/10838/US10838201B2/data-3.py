"""US10838201B2/data-3: camera lens, 15 elements, 49.66 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 49.66 / 1.24
HALF_FIELD = 23.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (223.541, 6.85, (1.804, 46.58)),  # 1
    (-51.775, 1.5, (1.738, 32.26)),
    (56.579, 0.2, None),
    (33.983, 7.65, (1.95375, 32.32)),
    (191.944, 0.4, None),  # 5
    (36.354, 1.4, (1.65412, 39.68)),
    (23.649, 9.58, None),
    (-80.008, 1.3, (1.66565, 35.64)),
    (39.501, 5.15, (2.001, 29.13)),
    (-883.91, 2.04, None),  # 10
    (0.0, 4.14, None),  # 11: stop
    (-70.654, 8.52, (1.59522, 67.74)),
    (-19.484, 1.2, (1.738, 32.26)),
    (317.429, 0.2, None),
    (68.67, 9.16, (1.76385, 48.51)),  # 15
    (-36.752, 1.3, (1.66565, 35.64)),
    (128.305, 1.21, None),
    (177.452, 7.4, (1.883, 40.76)),
    (-48.513, 1.0, None),
    (58.02, 9.9, (1.883, 40.76)),  # 20
    (-44.927, 1.43, (1.66565, 35.64)),
    (42.504, 7.2, None),
    (-47.989, 1.4, (1.6134, 44.27)),
    (65.04, 5.0, (1.854, 40.38)),
    (-233.207, 13.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.2126e-06, -3.55131e-09, -8.76822e-12, 8.3978e-15),
    18: (0.0, -4.66481e-06, -2.24063e-09, -2.58094e-12, 1.31311e-15),
    19: (0.0, -1.33031e-06, -2.62278e-09, -1.55136e-12, 0.0),
    25: (0.0, 3.57096e-06, 5.74477e-10, 1.72057e-12, 2.16305e-15),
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
