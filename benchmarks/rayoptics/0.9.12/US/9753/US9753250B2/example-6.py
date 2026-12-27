"""US9753250B2/example-6: camera lens, 13 elements, 12.34 mm, f/2. RayOptics 0.9.12.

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
EPD = 12.34 / 2
HALF_FIELD = 44.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.269, 0.8, (1.51633, 64.14)),  # 1
    (9.0, 2.88, None),
    (14.875, 0.98, (1.60738, 56.81)),
    (8.602, 6.46, None),
    (-12590.205, 2.32, (1.90366, 31.32)),  # 5
    (-27.922, 1.27, None),
    (-25.069, 0.51, (1.85026, 32.27)),
    (19.618, 0.0, (1.56384, 60.67)),
    (19.618, 2.96, (1.67003, 47.23)),
    (-42.674, 0.36, None),  # 10
    (21.47, 4.49, (1.58313, 59.38)),
    (-12.776, 1.0, None),
    (0.0, 2.5, None),  # 13: stop
    (-49.968, 0.4, (1.51633, 64.14)),
    (14.018, 3.41, None),  # 15
    (15.136, 4.1, (1.59522, 67.74)),
    (-25.857, 1.02, None),
    (1031.459, 2.16, (1.883, 40.76)),
    (-20.413, 0.0, (1.56384, 60.67)),
    (-20.413, 0.5, (1.80518, 25.42)),  # 20
    (25.428, 1.24, None),
    (179.815, 1.48, (1.8061, 40.92)),
    (-81.78, 8.99, None),
    (0.0, 0.65, (1.51633, 64.14)),
    (0.0, 0.85, None),  # 25
    (0.0, 1.9, (1.5231, 54.49)),
    (0.0, 0.76, (1.513, 64.12)),
    (0.0, 0.45, None),
    (0.0, 0.8, (1.507, 63.37)),
    (0.0, 0.75, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -5.51305e-05, -2.14822e-07, 0.0),
    12: (0.0, 4.41151e-05, 0.0, 0.0),
    22: (0.0, -7.18975e-05, 1.13351e-06, -1.62817e-08),
    23: (0.0, 4.15279e-05, 1.19588e-06, 0.0),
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
