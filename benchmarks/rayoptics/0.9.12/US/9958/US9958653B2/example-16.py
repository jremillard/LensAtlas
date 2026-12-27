"""US9958653B2/example-16: camera lens, 13 elements, 14.43 mm, f/1.28. RayOptics 0.9.12.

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
EPD = 14.43 / 1.28
HALF_FIELD = 41.335

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.301, 1.5, (1.48749, 70.23)),  # 1
    (17.105, 4.0, None),
    (22.655, 1.5, (1.497, 81.61)),
    (13.783, 5.65, None),
    (47.419, 4.91, (2.001, 29.14)),  # 5
    (-40.946, 1.5, (1.497, 81.61)),
    (17.739, 6.17, None),
    (-18.916, 1.2, (1.85478, 24.8)),
    (22.938, 5.88, (1.72916, 54.68)),
    (-30.236, 1.43, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (86.514, 5.5, (2.001, 29.14)),
    (-30.725, 0.4, None),
    (31.726, 7.58, (1.497, 81.61)),
    (-23.755, 1.2, (2.001, 29.14)),  # 15
    (-72.101, 2.1, None),
    (58.976, 1.2, (1.88202, 37.22)),
    (23.004, 7.69, None),
    (35.206, 1.5, (1.85478, 24.8)),
    (21.523, 7.64, (1.6935, 53.21)),  # 20
    (-23.391, 2.31, None),
    (-89.135, 1.5, (1.85478, 24.8)),
    (-355.544, 10.81, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 4.11853e-05, -5.16604e-07, 1.05864e-09),
    4: (0.0, 4.3867e-05, -6.01995e-07, -1.18982e-10),
    17: (0.0, -8.15788e-06, 1.62936e-07, -2.77428e-10),
    18: (0.0, -5.38507e-06, 1.41312e-07, -6.87814e-11),
    21: (0.0, 3.31222e-05, -3.47713e-08, 4.91193e-11),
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
