"""US10254509B2/example-5: camera lens, 13 elements, 24.49 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 24.49 / 1.43
HALF_FIELD = 24.055

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.02, 1.0, (1.48749, 70.23)),  # 1
    (16.482, 3.18, None),
    (26.739, 7.0, (1.9027, 31)),
    (-35.394, 1.0, (1.64769, 33.79)),
    (14.054, 11.4, None),  # 5
    (-13.956, 1.0, (1.85025, 30.05)),
    (-22.238, 0.2, None),
    (-45.704, 5.87, (1.58313, 59.38)),
    (-17.089, 1.0, None),
    (0.0, 1.0, None),  # 10: stop
    (30.788, 9.04, (1.59522, 67.74)),
    (-22.492, 1.0, (1.85025, 30.05)),
    (-32.851, 0.2, None),
    (330.238, 1.0, (1.53071, 55.69)),
    (23.483, 5.15, None),  # 15
    (22.646, 4.76, (1.53071, 55.69)),
    (-535.37, 1.45, None),
    (114.859, 3.0, (1.7432, 49.34)),
    (-166.459, 0.2, None),
    (31.695, 1.0, (1.68893, 31.07)),  # 20
    (14.971, 3.51, None),
    (78.208, 2.32, (1.804, 46.57)),
    (-79.338, 2.7, None),
    (-21.784, 1.0, (1.68893, 31.07)),
    (-31.308, 13.5, None),  # 25
    (0.0, 2.0, (1.51633, 64.14)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.57574e-06, -7.57764e-09, 7.98133e-12),
    8: (0.0, 7.40922e-06, 4.73722e-09, 0.0),
    9: (0.0, 1.58406e-06, 2.70273e-08, 2.01202e-11),
    14: (0.0, -9.59358e-06, -2.37979e-08, 0.0),
    15: (0.0, 1.7279e-05, -4.76454e-08, 5.31156e-11),
    16: (0.0, -1.02055e-06, -3.06189e-08, 0.0),
    17: (0.0, -1.43982e-05, 2.14247e-08, 0.0),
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
