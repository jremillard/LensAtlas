"""US9753250B2/example-15: camera lens, 11 elements, 24.5 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 24.5 / 1.45
HALF_FIELD = 44.455

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.321, 2.0, (1.48749, 70.23)),  # 1
    (29.302, 10.64, None),
    (49.251, 1.5, (1.497, 81.54)),
    (25.239, 15.65, None),
    (-241.536, 1.5, (1.51633, 64.14)),  # 5
    (50.935, 4.33, None),
    (46.046, 7.7, (2.00069, 25.46)),
    (-1985.913, 0.2, None),
    (27.46, 1.5, (1.56732, 42.82)),
    (21.349, 14.55, None),  # 10
    (-81.546, 1.5, (1.85478, 24.8)),
    (27.67, 10.8, (1.72916, 54.68)),
    (-77.224, 0.2, None),
    (42.618, 9.1, (1.72903, 54.04)),
    (-46.941, 1.0, None),  # 15
    (0.0, 4.0, None),  # 16: stop
    (167.416, 1.5, (1.58313, 59.38)),
    (27.078, 13.67, None),
    (45.268, 8.02, (1.72916, 54.68)),
    (-34.847, 0.69, None),  # 20
    (427.683, 1.5, (1.59551, 39.24)),
    (28.13, 22.95, None),
    (0.0, 2.5, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -4.49684e-06, -2.7948e-09, 3.4298e-12),
    15: (0.0, 2.09734e-06, -3.08647e-09, 0.0),
    17: (0.0, 6.93315e-06, -3.11419e-08, 0.0),
    18: (0.0, 1.03662e-05, -2.15117e-08, -5.95705e-11),
    19: (0.0, -4.95881e-06, 7.19135e-09, -1.10419e-11),
    20: (0.0, 7.61929e-06, -2.45117e-09, 0.0),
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
