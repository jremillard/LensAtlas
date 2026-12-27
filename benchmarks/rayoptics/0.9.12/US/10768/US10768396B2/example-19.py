"""US10768396B2/example-19: wide-angle lens, 19 elements, 5.915 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 5.915 / 2.88
HALF_FIELD = 62.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.77, 3.0, (1.6968, 55.53)),  # 1
    (28.115, 7.5, None),
    (17.448, 2.849, (1.497, 81.61)),
    (7.561, 13.699, None),
    (21.729, 1.5, (1.497, 81.61)),  # 5
    (12.893, 5.572, None),
    (-51.538, 1.15, (1.804, 46.57)),
    (20.865, 1.699, None),
    (27.197, 3.688, (1.90366, 31.32)),
    (-733.544, 15.553, None),  # 10
    (253.308, 2.067, (1.61772, 49.81)),
    (-42.589, 1.0, None),
    (44.082, 0.783, (1.7552, 27.51)),
    (12.857, 4.036, (1.6398, 34.46)),
    (378.385, 5.761, None),  # 15
    (0.0, 1.1, None),  # 16: stop
    (-58.439, 1.815, (1.497, 81.54)),
    (-16.206, 1.444, None),
    (-21.309, 0.7, (1.91082, 35.25)),
    (78.965, 0.01, None),  # 20
    (31.783, 2.986, (1.84666, 23.78)),
    (-19.176, 0.12, None),
    (-17.598, 0.7, (1.90366, 31.32)),
    (195.353, 6.373, None),
    (16.026, 2.899, (1.497, 81.54)),  # 25
    (-139.738, 0.103, None),
    (71.053, 0.715, (1.83481, 42.71)),
    (15.246, 4.421, (1.497, 81.61)),
    (-36.26, 0.1, None),
    (36.717, 5.5, (1.43875, 94.93)),  # 30
    (-13.883, 0.101, None),
    (-28.774, 0.705, (1.51823, 58.9)),
    (13.805, 5.165, (1.497, 81.54)),
    (-31.841, 0.302, None),
    (-39.432, 1.008, (1.6935, 53.18)),  # 35
    (111.173, 14.638, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.955, -3.791e-05, -3.2444e-08, 2.9294e-10, -4.8218e-13, 3.0243e-16),
    4: (-0.8942, 3.559e-05, -1.7644e-07, -2.1108e-09, 2.6824e-12, 7.6334e-15),
    5: (-1.5569, -1.797e-04, 2.9229e-07, 2.3557e-09, -1.0363e-11, 1.2577e-14),
    6: (-6.6194, 8.0499e-05, -3.1928e-06, 4.4037e-08, -2.6017e-10, 6.6298e-13),
    12: (0.0, 8.2619e-07, 2.2008e-08, 1.7452e-11, 2.8868e-13, 0.0),
    25: (0.0, -3.7091e-05, 7.5554e-07, 1.2814e-09, 9.4273e-11, 0.0),
    26: (0.0, 6.1147e-05, 1.032e-06, 3.7517e-09, 1.5257e-10, 0.0),
    36: (0.0, 8.8665e-05, 3.1956e-07, -2.1537e-09, 7.2527e-11, -4.1852e-13),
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
