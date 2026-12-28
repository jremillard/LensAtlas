"""US12554178B2/example-6: telephoto lens, 17 elements, 179.74 mm, f/3.61. RayOptics 0.9.12.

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
EPD = 179.74 / 3.61
HALF_FIELD = 6.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (137.765, 5.14, (1.48749, 70.2)),  # 1
    (-281.582, 0.13, None),
    (91.383, 4.03, (1.85045, 24.1)),
    (265.043, 0.13, None),
    (55.834, 6.98, (1.4959, 82.3)),  # 5
    (-803.214, 1.87, (1.90057, 37.4)),
    (45.295, 60.69, None),
    (61.343, 5.09, (1.49626, 81.9)),
    (-191.306, 0.2, None),
    (63.177, 1.38, (1.65679, 33.4)),  # 10
    (35.567, 4.89, (1.49594, 82.2)),
    (1015.441, 2.91, None),
    (0.0, 2.97, None),  # 13: stop
    (-441.273, 1.82, (1.8727, 40)),
    (45.301, 2.93, None),  # 15
    (-86.856, 1.92, (1.5506, 73.5)),
    (59.078, 2.34, (1.92307, 18.9)),
    (91.53, 2.76, None),
    (132.865, 5.52, (1.58313, 59.4)),
    (-45.861, 5.21, None),  # 20
    (41.795, 5.23, (1.497, 81.5)),
    (-49.974, 1.73, None),
    (-53.451, 1.68, (1.58313, 59.4)),
    (171.716, 2.08, None),
    (-715.192, 3.55, (1.72815, 54.8)),  # 25
    (-37.815, 1.69, (1.49686, 81.8)),
    (29.514, 3.67, None),
    (-74.124, 1.95, (1.49677, 81.8)),
    (96.84, 18.07, None),
    (47.841, 5.82, (1.50014, 75)),  # 30
    (2136.195, 39.06, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 1.66443e-06, -1.27178e-08, 8.42385e-11, -3.46335e-13),
    20: (0.0, -5.27117e-08, -6.27583e-09, 5.90998e-11, -2.85565e-13),
    21: (0.0, -1.0021e-06, 5.17853e-09, -2.89728e-11, 6.91598e-14),
    22: (0.0, 4.38864e-06, 3.76368e-09, -2.97459e-11, 7.92153e-14),
    23: (0.0, -4.34639e-06, 6.23992e-08, -2.59621e-10, 4.42919e-13),
    24: (0.0, -4.37763e-06, 6.2806e-08, -2.73663e-10, 5.0578e-13),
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
