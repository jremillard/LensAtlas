"""US9958653B2/example-5: camera lens, 13 elements, 14.43 mm, f/1.25. RayOptics 0.9.12.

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
EPD = 14.43 / 1.25
HALF_FIELD = 41.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.0, 1.5, (1.51633, 64.14)),  # 1
    (18.17, 4.0, None),
    (28.573, 1.5, (1.43875, 94.93)),
    (15.059, 5.57, None),
    (39.782, 1.5, (1.497, 81.61)),  # 5
    (21.771, 6.21, (2.001, 29.13)),
    (-163.886, 1.0, (1.51633, 64.14)),
    (15.085, 7.58, None),
    (-20.995, 1.2, (1.84666, 23.78)),
    (20.978, 6.12, (1.72916, 54.68)),  # 10
    (-34.822, 1.4, None),
    (0.0, 1.0, None),  # 12: stop
    (83.738, 6.07, (1.90366, 31.32)),
    (-27.721, 0.4, None),
    (22.24, 8.81, (1.43875, 94.93)),  # 15
    (-22.947, 1.2, (2.001, 29.13)),
    (-60.576, 2.1, None),
    (108.64, 1.2, (1.7432, 49.34)),
    (22.708, 6.73, None),
    (45.35, 6.49, (1.72903, 54.04)),  # 20
    (-18.174, 0.4, None),
    (-32.398, 1.5, (1.80518, 25.42)),
    (-99.166, 11.33, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -6.23121e-06, 1.18132e-08, -1.23403e-10),
    18: (0.0, 4.49362e-05, -2.7014e-07, 3.65234e-10),
    19: (0.0, 6.80175e-05, -1.65974e-07, -4.13549e-10),
    20: (0.0, -8.97352e-07, 7.39063e-08, -2.52588e-10),
    21: (0.0, 3.80931e-05, -7.73568e-09, 1.2869e-10),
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
