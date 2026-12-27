"""US10830991B2/example-1: wide-angle lens, 16 elements, 10.2 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 10.2 / 1.42
HALF_FIELD = 49.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.908, 2.0, (1.72916, 54.68)),  # 1
    (20.321, 4.58, None),
    (28.0, 2.0, (1.6935, 53.21)),
    (10.885, 5.0, None),
    (18.379, 5.54, (1.84666, 23.78)),  # 5
    (74.991, 1.5, (2.001, 29.14)),
    (17.663, 5.93, None),
    (-18.5, 1.5, (1.497, 81.61)),
    (-266.02, 7.1, (1.834, 37.16)),
    (-31.031, 3.17, None),  # 10
    (56.548, 6.58, (1.72916, 54.68)),
    (-31.211, 1.5, (1.69895, 30.13)),
    (22.754, 4.0, (1.43875, 94.93)),
    (182.833, 0.4, None),
    (25.179, 4.98, (1.80518, 25.42)),  # 15
    (1424.62, 1.2, None),
    (0.0, 1.2, None),  # 17: stop
    (43.741, 4.66, (1.43875, 94.93)),
    (-35.941, 0.4, None),
    (-78.587, 4.26, (1.43875, 94.93)),  # 20
    (-16.468, 1.5, (1.64769, 33.79)),
    (80.038, 4.31, None),
    (-69.005, 2.0, (1.88202, 37.22)),
    (-56.741, 1.79, None),
    (32.952, 7.31, (1.43875, 94.93)),  # 25
    (-16.318, 2.1, None),
    (-50.0, 2.0, (2.00069, 25.46)),
    (-60.0, 10.81, None),
    (0.0, 4.0, (1.51633, 64.1)),
    (0.0, 0.8, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.025, 4.6783e-05, 1.90334e-08, 3.68882e-10, 0.0),
    23: (0.0, 5.61311e-05, 4.2264e-07, -4.6019e-09, 0.0),
    24: (0.0, 1.08489e-04, 5.29311e-07, -2.43622e-09, -8.44061e-12),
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
