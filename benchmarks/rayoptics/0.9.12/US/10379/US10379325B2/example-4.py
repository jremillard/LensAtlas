"""US10379325B2/example-4: camera lens, 12 elements, 83.3 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 83.3 / 1.24
HALF_FIELD = 14.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (97.201, 4.81, (1.90043, 37.37)),  # 1
    (148.986, 1.0, None),
    (66.353, 11.54, (1.43875, 94.93)),
    (-632.509, 0.14, None),
    (-1414.424, 2.4, (1.62606, 39.09)),  # 5
    (69.003, 11.05, None),
    (59.918, 5.91, (1.90043, 37.37)),
    (147.457, 0.15, None),
    (37.666, 10.38, (1.59522, 67.74)),
    (164.39, 1.8, None),  # 10
    (176.546, 2.37, (1.6546, 37.95)),
    (22.719, 10.92, None),
    (0.0, 6.68, None),  # 13: stop
    (-36.132, 1.36, (1.6869, 35)),
    (42.732, 12.48, (1.883, 40.76)),  # 15
    (-37.34, 0.98, None),
    (-32.889, 1.35, (1.72439, 32.05)),
    (76.992, 8.48, (1.76385, 48.51)),
    (-71.354, 0.15, None),
    (1571.279, 5.37, (1.88202, 37.22)),  # 20
    (-75.713, 1.53, None),
    (24017.317, 2.21, (1.95375, 32.32)),
    (-437.17, 37.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -2.29028e-06, -8.76024e-09, 1.93054e-11, -3.50986e-14),
    21: (1.7382, -9.97607e-07, -9.31403e-09, 2.03945e-11, -3.31404e-14),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
