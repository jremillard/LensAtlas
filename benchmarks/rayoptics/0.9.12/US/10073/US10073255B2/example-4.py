"""US10073255B2/example-4: camera lens, 15 elements, 16.67 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 16.67 / 1.24
HALF_FIELD = 33.775

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.06, 2.48, (1.48749, 70.23)),  # 1
    (15.89, 6.27, None),
    (36.526, 2.5, (1.497, 81.61)),
    (14.421, 4.13, None),
    (40.489, 5.59, (2.001, 29.13)),  # 5
    (-40.489, 1.3, (1.60342, 38.03)),
    (21.327, 5.94, None),
    (-18.152, 1.5, (1.673, 38.15)),
    (51.277, 4.81, (1.59282, 68.63)),
    (-51.277, 0.24, None),  # 10
    (-86.319, 4.02, (1.762, 40.1)),
    (-27.68, 1.0, None),
    (0.0, 1.5, None),  # 13: stop
    (48.618, 7.37, (1.59282, 68.63)),
    (-48.618, 0.2, None),  # 15
    (76.695, 1.59, (1.84666, 23.78)),
    (45.653, 5.54, (1.437, 95.1)),
    (-94.33, 0.2, None),
    (81.029, 2.49, (1.7432, 49.34)),
    (38.257, 2.66, None),  # 20
    (51.308, 8.63, (1.497, 81.61)),
    (-26.655, 1.98, None),
    (247.923, 2.14, (1.85025, 30.05)),
    (-99.447, 1.0, (1.6668, 33.05)),
    (19.8, 7.57, None),  # 25
    (29.883, 5.18, (1.59282, 68.63)),
    (-53.477, 11.0, None),
    (0.0, 4.11, (1.51633, 64.14)),
    (0.0, 2.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.39453e-06, -5.82819e-08, 1.46593e-10),
    4: (-0.828, 2.81137e-05, -6.66953e-08, 2.46322e-13),
    19: (0.0, -3.96187e-07, 1.84354e-08, -1.16042e-10),
    20: (0.0, 1.87054e-05, 8.61743e-08, -4.73479e-11),
    21: (0.0, 1.05728e-05, 7.4274e-08, -4.38814e-11),
    22: (0.0, 1.35526e-05, -2.20924e-08, -2.06785e-11),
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
