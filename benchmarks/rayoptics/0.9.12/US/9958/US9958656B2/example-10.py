"""US9958656B2/example-10: wide-angle lens, 19 elements, 6.11 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 6.11 / 2.88
HALF_FIELD = 61.275

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.425, 3.0, (1.72916, 54.68)),  # 1
    (26.306, 7.5, None),
    (17.448, 2.85, (1.497, 81.61)),
    (7.561, 13.7, None),
    (21.729, 1.5, (1.497, 81.61)),  # 5
    (12.893, 5.57, None),
    (-51.538, 1.15, (1.804, 46.57)),
    (20.865, 1.7, None),
    (27.197, 3.69, (1.90366, 31.32)),
    (-733.544, 15.55, None),  # 10
    (253.308, 2.07, (1.61772, 49.81)),
    (-42.589, 1.0, None),
    (44.082, 0.78, (1.7552, 27.51)),
    (12.857, 4.04, (1.6398, 34.46)),
    (378.385, 5.76, None),  # 15
    (0.0, 1.1, None),  # 16: stop
    (-58.439, 1.82, (1.497, 81.54)),
    (-16.206, 1.44, None),
    (-21.309, 0.7, (1.91082, 35.25)),
    (78.965, 0.01, None),  # 20
    (31.783, 2.99, (1.84666, 23.78)),
    (-19.176, 0.12, None),
    (-17.598, 0.7, (1.90366, 31.32)),
    (195.353, 6.37, None),
    (16.026, 2.9, (1.497, 81.54)),  # 25
    (-139.738, 0.1, None),
    (71.053, 0.72, (1.83481, 42.71)),
    (15.246, 4.42, (1.497, 81.61)),
    (-36.26, 0.1, None),
    (36.717, 5.5, (1.43875, 94.93)),  # 30
    (-13.883, 0.1, None),
    (-28.774, 0.71, (1.51823, 58.9)),
    (13.805, 5.16, (1.497, 81.54)),
    (-31.841, 0.3, None),
    (-39.432, 1.01, (1.6935, 53.18)),  # 35
    (111.173, 14.6, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.955, -3.79095e-05, -3.24438e-08, 2.92944e-10, -4.82184e-13, 3.02433e-16),
    4: (-0.894, 3.55903e-05, -1.7644e-07, -2.11083e-09, 2.68243e-12, 7.6334e-15),
    5: (-1.557, -1.79704e-04, 2.92287e-07, 2.35566e-09, -1.0363e-11, 1.25767e-14),
    6: (-6.619, 8.04992e-05, -3.19281e-06, 4.40368e-08, -2.60172e-10, 6.62983e-13),
    12: (0.0, 8.26189e-07, 2.20076e-08, 1.74523e-11, 2.88681e-13, 0.0),
    25: (0.0, -3.70907e-05, 7.55536e-07, 1.28139e-09, 9.42729e-11, 0.0),
    26: (0.0, 6.11474e-05, 1.03197e-06, 3.75171e-09, 1.52568e-10, 0.0),
    36: (0.0, 8.86652e-05, 3.19556e-07, -2.15373e-09, 7.25268e-11, -4.18521e-13),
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
