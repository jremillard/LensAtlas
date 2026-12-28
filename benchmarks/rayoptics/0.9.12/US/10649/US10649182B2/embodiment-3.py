"""US10649182B2/embodiment-3: miniature camera lens, 6 elements, 3.305 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.305 / 2.2
HALF_FIELD = 41.71

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.02, None),  # 1: stop
    (3.429, 0.202, (1.6713, 19.24)),
    (1.32, 0.043, None),
    (1.707, 0.238, (1.6713, 19.24)),
    (4.52, 0.03, None),  # 5
    (1.658, 0.612, (1.5445, 55.99)),
    (-100.922, 0.546, None),
    (-4.167, 0.31, (1.883, 40.77)),
    (-2.379, 0.344, None),
    (-0.747, 0.25, (1.6713, 19.24)),  # 10
    (-1.147, 0.03, None),
    (1.446, 0.97, (1.5352, 56.09)),
    (1.37, 0.826, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-73.965, -1.6606e-01, 2.7369e-01, -2.1798e-01, -4.5441e-02, 1.2997e-01, 3.5188e-01, -4.5147e-01),
    3: (-8.826, -3.2533e-01, 1.8909e-01, 1.7168e-01, -2.0852e-01, 3.4937e-02, 8.9491e-03, -1.4346e-01),
    4: (1.9502, -2.8499e-01, 1.7582e-02, 1.5622e-02, -2.2926e-02, -1.7924e-01, 6.0122e-02, -1.8539e-01),
    5: (-93.983, 1.8391e-01, 6.3676e-03, -3.389e-01, 1.4205e-01, 2.1523e-01, -2.0492e-01, 4.7298e-02),
    6: (1.2129, -1.2839e-01, 1.4028e-01, -2.546e-01, 1.721e-02, 2.262e-01, -2.0456e-01, 4.7379e-02),
    7: (-109.91, -7.309e-02, -4.1303e-02, -8.7215e-03, -4.8266e-02, 6.1523e-02, -4.0644e-02, 1.6625e-02),
    8: (-3.993, -1.2164e-01, -3.0237e-02, 1.7105e-03, -8.0767e-04, 4.5256e-02, 4.7315e-02, -4.7228e-02),
    9: (3.1096, -8.4786e-02, 2.4404e-02, -5.534e-03, 2.9525e-03, 4.7779e-02, 3.1253e-02, -3.1393e-02),
    10: (-4.3546, -1.5613e-01, 1.3677e-02, -3.2304e-02, 2.4729e-02, 3.5929e-02, -2.6877e-03, -1.9855e-02),
    11: (-4.8915, -4.6632e-02, -1.0908e-02, 1.2437e-02, 4.0792e-03, 1.4876e-03, 8.1243e-04, -5.947e-04),
    12: (-12.298, -1.1843e-01, 2.046e-02, 1.6788e-03, 1.8219e-07, -8.595e-05, -2.4028e-05, 5.018e-06),
    13: (-4.9721, -5.8753e-02, 1.5137e-02, -2.8381e-03, 2.4539e-04, 5.6458e-07, -1.6959e-06, 7.6092e-08),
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
