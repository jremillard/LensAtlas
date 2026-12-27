"""US9753250B2/example-16: camera lens, 12 elements, 24.5 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 24.5 / 1.45
HALF_FIELD = 44.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.863, 2.0, (1.48749, 70.23)),  # 1
    (27.935, 9.26, None),
    (42.259, 1.5, (1.497, 81.54)),
    (22.174, 15.55, None),
    (-426.758, 1.5, (1.51633, 64.14)),  # 5
    (41.883, 6.68, (2.00069, 25.46)),
    (1318.081, 0.2, None),
    (29.655, 1.5, (1.60562, 43.7)),
    (21.775, 9.9, None),
    (-88.475, 1.5, (1.85478, 24.8)),  # 10
    (29.561, 10.35, (1.72916, 54.68)),
    (-73.426, 1.67, None),
    (49.889, 9.59, (1.72903, 54.04)),
    (-39.569, 1.0, None),
    (0.0, 4.0, None),  # 15: stop
    (239.542, 1.5, (1.58313, 59.38)),
    (29.798, 15.27, None),
    (48.91, 8.34, (1.72916, 54.68)),
    (-32.801, 0.2, None),
    (-1003.642, 4.99, (1.72916, 54.68)),  # 20
    (-39.24, 1.5, (1.6398, 34.46)),
    (31.117, 19.5, None),
    (0.0, 2.5, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -5.28496e-06, -4.77651e-09, 6.32884e-12),
    14: (0.0, 4.57769e-07, -3.11361e-09, -3.02206e-13),
    16: (0.0, 8.8065e-06, -3.52603e-08, 0.0),
    17: (0.0, 1.2347e-05, -2.56948e-08, -5.18706e-11),
    18: (0.0, -5.97175e-06, 1.94629e-09, 3.92263e-12),
    19: (0.0, 8.71036e-06, -8.34299e-09, 1.51616e-11),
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
