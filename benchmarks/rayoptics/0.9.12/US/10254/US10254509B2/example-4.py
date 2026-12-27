"""US10254509B2/example-4: camera lens, 14 elements, 34.3 mm, f/1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 34.3 / 1.48
HALF_FIELD = 31.235

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.842, 2.0, (1.48749, 70.23)),  # 1
    (23.123, 9.89, None),
    (275.962, 2.0, (1.437, 95.1)),
    (31.624, 3.86, None),
    (155.242, 4.1, (1.92119, 23.96)),  # 5
    (-82.944, 1.5, (1.59282, 68.63)),
    (-148.594, 9.53, None),
    (-34.032, 1.5, (1.85478, 24.8)),
    (145.734, 0.2, None),
    (46.271, 10.2, (1.864, 40.58)),  # 10
    (-38.11, 11.03, None),
    (0.0, 1.5, None),  # 12: stop
    (194.162, 8.83, (1.497, 81.61)),
    (-23.318, 1.5, (1.85478, 24.8)),
    (101.786, 4.15, None),  # 15
    (-58.386, 5.87, (1.94595, 17.98)),
    (-31.925, 4.19, None),
    (32.251, 11.75, (1.53071, 55.69)),
    (-61.461, 2.0, None),
    (-104.744, 3.05, (1.437, 95.1)),  # 20
    (-44.736, 0.2, None),
    (30.278, 1.5, (1.85478, 24.8)),
    (20.46, 12.25, None),
    (-27.451, 1.5, (1.63493, 23.9)),
    (-192.861, 0.2, None),  # 25
    (61.971, 4.23, (1.92119, 23.96)),
    (928.539, 12.96, None),
    (0.0, 2.5, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -1.11571e-05, -2.2833e-09, -4.32715e-12),
    10: (0.0, -9.41858e-06, 4.81133e-09, -1.51374e-12),
    18: (0.0, -6.37201e-06, -4.40592e-09, -4.25233e-13),
    19: (0.0, -1.14309e-06, -5.21476e-09, 4.47848e-12),
    20: (0.0, 7.40261e-07, -5.59363e-09, -4.63037e-12),
    21: (0.0, 6.57957e-07, 6.67078e-09, -1.25454e-11),
    24: (0.0, -8.37421e-06, 8.40465e-09, -2.85295e-11),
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
