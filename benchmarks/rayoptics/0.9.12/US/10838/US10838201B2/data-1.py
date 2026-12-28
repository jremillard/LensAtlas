"""US10838201B2/data-1: camera lens, 15 elements, 51.5 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 51.5 / 1.24
HALF_FIELD = 22.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.909, 8.39, (1.76802, 49.2)),  # 1
    (-68.211, 1.5, (1.738, 32.3)),
    (77.682, 0.2, None),
    (40.481, 6.87, (1.95375, 32.3)),
    (855.015, 0.2, None),  # 5
    (74.822, 1.4, (1.65412, 39.7)),
    (25.21, 6.56, None),
    (-1195.622, 1.2, (1.66565, 35.6)),
    (31.561, 4.14, (2.001, 29.1)),
    (75.602, 3.47, None),  # 10
    (0.0, 3.09, None),  # 11: stop
    (-92.693, 7.53, (1.43875, 94.7)),
    (-21.093, 1.2, (1.72047, 34.7)),
    (349.334, 0.2, None),
    (55.42, 10.37, (1.76385, 48.5)),  # 15
    (-29.287, 1.3, (1.66565, 35.6)),
    (55.742, 0.71, None),
    (65.419, 8.32, (1.854, 40.4)),
    (-49.838, 1.0, None),
    (52.651, 10.03, (1.883, 40.8)),  # 20
    (-47.216, 1.5, (1.66565, 35.6)),
    (41.182, 7.53, None),
    (-48.251, 1.4, (1.6134, 44.3)),
    (151.332, 3.9, (1.854, 40.4)),
    (-163.746, 14.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.39341e-06, -4.81896e-10, 7.22917e-14, 2.22678e-17, 0.0),
    18: (0.0, -2.25923e-06, 8.73754e-10, -3.92386e-12, -8.48899e-18, 0.0),
    19: (0.0, 1.43503e-06, 8.01071e-10, -1.43275e-12, 0.0, 0.0),
    25: (0.0, 2.90301e-06, 2.73324e-10, 1.09277e-11, -1.31337e-14, 5.68359e-18),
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
