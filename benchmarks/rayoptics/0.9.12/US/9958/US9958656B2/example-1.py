"""US9958656B2/example-1: wide-angle lens, 19 elements, 6.12 mm, f/4.08. RayOptics 0.9.12.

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
EPD = 6.12 / 4.08
HALF_FIELD = 62.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.443, 2.0, (1.804, 46.57)),  # 1
    (23.0, 6.26, None),
    (25.382, 2.0, (1.497, 81.61)),
    (10.6, 11.4, None),
    (448.751, 2.0, (1.497, 81.61)),  # 5
    (27.675, 7.33, None),
    (-35.532, 1.0, (1.43875, 94.93)),
    (80.227, 0.53, None),
    (87.708, 2.99, (1.69895, 30.13)),
    (-69.531, 24.21, None),  # 10
    (26.3, 0.8, (1.762, 40.1)),
    (7.75, 2.45, (1.73077, 40.51)),
    (46.819, 6.44, None),
    (0.0, 1.0, None),  # 14: stop
    (39.718, 1.7, (1.8081, 22.76)),  # 15
    (-47.39, 0.84, None),
    (130.846, 0.8, (1.854, 40.39)),
    (11.091, 2.32, (1.497, 81.61)),
    (-33.188, 1.26, None),
    (-10.408, 0.5, (1.64769, 33.79)),  # 20
    (-58.774, 0.2, None),
    (-672.983, 0.5, (1.5725, 57.74)),
    (27.926, 3.17, (1.497, 81.61)),
    (-13.89, 0.2, None),
    (-236.345, 1.87, (1.43875, 94.93)),  # 25
    (-26.238, 0.2, None),
    (29.721, 0.5, (1.717, 47.92)),
    (18.656, 0.3, None),
    (18.367, 4.0, (1.43875, 94.93)),
    (-20.562, 0.69, None),  # 30
    (35.22, 0.56, (1.51633, 64.14)),
    (14.028, 4.06, None),
    (35.367, 0.53, (1.8061, 40.92)),
    (18.411, 0.7, None),
    (17.853, 3.86, (1.51633, 64.06)),  # 35
    (-247.728, 15.36, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, -1.07909e-05, -2.02966e-09, 0.0),
    4: (-2.093, 4.6959e-06, -4.70577e-08, 0.0),
    5: (-1.0, 3.2964e-06, -2.88879e-09, 0.0),
    6: (-0.949, 2.39408e-05, -7.49904e-08, 2.6714e-10),
    13: (-1.0, 3.81583e-06, 1.14549e-07, 0.0),
    35: (-1.0, -3.18526e-05, 2.34882e-08, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
