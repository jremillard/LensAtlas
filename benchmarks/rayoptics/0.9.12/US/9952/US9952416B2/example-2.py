"""US9952416B2/example-2: camera lens, 14 elements, 49 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 49 / 1.41
HALF_FIELD = 24.39

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (72.832, 2.06, (1.51633, 64.14)),  # 1
    (33.439, 16.38, None),
    (-53.919, 2.0, (1.64769, 33.79)),
    (83.979, 8.11, (2.00069, 25.46)),
    (-107.153, 1.97, None),  # 5
    (58.391, 11.82, (1.6968, 55.53)),
    (-43.427, 1.5, (1.74077, 27.79)),
    (97.492, 10.12, None),
    (-40.473, 1.5, (1.69895, 30.13)),
    (82.697, 8.74, (1.43875, 94.93)),  # 10
    (-70.821, 0.76, None),
    (221.816, 8.63, (1.84666, 23.78)),
    (-65.844, 1.2, None),
    (0.0, 12.67, None),  # 14: stop
    (35.187, 12.0, (1.497, 81.61)),  # 15
    (157.338, 0.44, None),
    (32.095, 12.0, (1.43875, 94.93)),
    (-270.555, 2.59, (1.64769, 33.79)),
    (37.108, 4.29, None),
    (-140.818, 2.0, (1.88202, 37.22)),  # 20
    (282.542, 4.5, None),
    (178.092, 5.96, (1.6516, 58.55)),
    (-63.32, 4.43, None),
    (-50.42, 2.0, (1.84666, 23.78)),
    (-126.917, 13.95, None),  # 25
    (0.0, 2.4, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.16574e-06, -1.51769e-09, 1.19325e-12, 0.0),
    2: (0.0, 7.45073e-07, -1.98214e-09, 5.16275e-13, 0.0),
    15: (0.0, 1.21497e-06, 3.62905e-10, 1.07171e-12, 0.0),
    16: (0.0, 1.75742e-07, -1.99527e-09, 5.36732e-13, 0.0),
    21: (0.0, 1.26443e-05, 1.21726e-08, 1.20869e-11, 2.14183e-14),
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
