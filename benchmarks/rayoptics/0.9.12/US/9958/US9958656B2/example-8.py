"""US9958656B2/example-8: wide-angle lens, 15 elements, 7.14 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 7.14 / 2.84
HALF_FIELD = 56.015

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.75, 2.7, (1.72916, 54.68)),  # 1
    (20.15, 4.1, None),
    (17.017, 3.0, (1.8061, 40.88)),
    (8.773, 11.01, None),
    (-88.459, 1.15, (1.437, 95.1)),  # 5
    (17.864, 3.68, None),
    (25.15, 2.5, (1.90366, 31.32)),
    (44.634, 16.46, None),
    (33.761, 3.79, (1.59201, 67.02)),
    (-326.845, 7.05, None),  # 10
    (0.0, 5.15, None),  # 11: stop
    (-35.0, 0.7, (2.00069, 25.46)),
    (963.652, 0.65, None),
    (65.292, 2.46, (1.84666, 23.78)),
    (-25.858, 0.5, None),  # 15
    (-34.852, 0.7, (1.91082, 35.25)),
    (765.081, 7.84, None),
    (15.416, 3.35, (1.497, 81.61)),
    (-769.308, 0.15, None),
    (23.354, 1.83, (1.804, 46.58)),  # 20
    (10.306, 4.31, (1.437, 95.1)),
    (39.932, 0.53, None),
    (16.986, 6.1, (1.437, 95.1)),
    (-18.122, 0.15, None),
    (-91.369, 0.85, (1.762, 40.1)),  # 25
    (22.184, 3.97, (1.437, 95.1)),
    (-24.379, 2.41, (1.6935, 53.18)),
    (-73.437, 14.64, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.772, -3.92747e-05, 1.50395e-08, 1.18115e-10, -1.9618e-13, -2.5965e-17),
    4: (-0.994, -1.02952e-05, -1.74449e-07, 2.73995e-10, 4.31904e-12, -1.74697e-14),
    9: (0.0, 6.4642e-05, 1.96489e-07, 2.9923e-09, 2.07686e-11, 0.0),
    10: (0.0, 7.93076e-05, 1.81734e-07, 5.20927e-09, 3.46579e-11, 0.0),
    18: (0.0, -4.14573e-07, 2.65414e-07, -4.10155e-09, 5.55192e-11, 0.0),
    19: (0.0, 4.66839e-05, 4.51038e-07, -6.38088e-09, 7.65812e-11, 0.0),
    28: (0.0, 8.52243e-05, 4.42744e-07, -2.52365e-09, 4.41834e-11, -1.38054e-13),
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
