"""US10254509B2/example-2: camera lens, 14 elements, 28.6 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 28.6 / 1.45
HALF_FIELD = 36.025

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.621, 2.0, (1.48749, 70.23)),  # 1
    (23.29, 8.41, None),
    (58.53, 2.0, (1.437, 95.1)),
    (25.251, 8.62, None),
    (260.705, 4.07, (1.92119, 23.96)),  # 5
    (-71.36, 1.5, (1.59282, 68.63)),
    (-412.61, 11.9, None),
    (-44.2, 1.5, (1.85478, 24.8)),
    (96.27, 0.2, None),
    (46.511, 10.28, (1.864, 40.58)),  # 10
    (-36.645, 7.28, None),
    (0.0, 1.5, None),  # 12: stop
    (348.583, 8.61, (1.497, 81.61)),
    (-22.531, 1.5, (1.85478, 24.8)),
    (120.618, 4.11, None),  # 15
    (-58.386, 5.87, (1.94595, 17.98)),
    (-31.925, 3.77, None),
    (32.797, 12.32, (1.53071, 55.69)),
    (-55.31, 2.0, None),
    (-117.622, 3.25, (1.437, 95.1)),  # 20
    (-44.727, 0.2, None),
    (39.517, 1.5, (1.85478, 24.8)),
    (22.768, 10.48, None),
    (-38.744, 1.5, (1.63493, 23.9)),
    (-523.512, 0.2, None),  # 25
    (50.661, 3.96, (1.92119, 23.96)),
    (156.766, 12.96, None),
    (0.0, 2.5, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -8.84326e-06, -4.08863e-09, -1.21868e-11),
    10: (0.0, -8.07548e-06, 3.68257e-09, -6.3879e-13),
    18: (0.0, -5.99428e-06, -3.3044e-09, -5.72177e-13),
    19: (0.0, 6.92125e-07, -6.28603e-09, 5.7972e-12),
    20: (0.0, 1.31122e-06, -3.79776e-09, -8.97321e-12),
    21: (0.0, 1.43376e-06, 7.86969e-09, -1.68908e-11),
    24: (0.0, -1.61088e-05, -2.42242e-09, -4.70658e-11),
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
