"""US11300763B2/example-5: telephoto lens, 20 elements, 489.83 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 489.83 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (224.322, 10.73, (1.617, 62.8)),  # 1
    (-2298.79, 162.69, None),
    (60.451, 10.02, (1.43387, 95.1)),
    (3457.269, 0.2, None),
    (470.68, 1.8, (1.85478, 24.8)),  # 5
    (47.276, 0.43, None),
    (47.033, 8.32, (1.43387, 95.1)),
    (285.083, 18.88, None),
    (0.0, 2.0, None),  # 9: stop
    (47.188, 4.96, (1.89286, 20.4)),  # 10
    (160.551, 0.3, None),
    (109.879, 1.5, (1.8042, 46.5)),
    (30.776, 6.91, (1.43875, 94.7)),
    (133.954, 2.0, None),
    (982.964, 1.2, (1.83481, 42.7)),  # 15
    (57.866, 16.29, None),
    (165.576, 2.99, (1.43875, 94.7)),
    (-110.306, 6.71, None),
    (114.097, 3.62, (1.8, 29.8)),
    (-76.911, 1.3, (1.6968, 55.5)),  # 20
    (46.536, 2.81, None),
    (-84.72, 1.2, (1.72916, 54.7)),
    (121.397, 4.81, None),
    (36.775, 4.45, (1.54814, 45.8)),
    (697.08, 2.15, None),  # 25
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 17.17, None),
    (130.003, 4.29, (1.6134, 44.3)),
    (-68.119, 1.2, (1.59522, 67.7)),
    (28.425, 0.2, None),  # 30
    (28.46, 12.04, (1.66565, 35.6)),
    (-31.688, 1.2, (1.94595, 18)),
    (-164.733, 2.36, None),
    (-45.396, 1.4, (1.43875, 94.7)),
    (99.036, 5.09, (1.66565, 35.6)),  # 35
    (-68.698, 2.5, None),
    (-32.793, 1.6, (1.497, 81.6)),
    (-65.842, 55.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.67032e-09, -1.93063e-13, 3.23293e-18, -7.35981e-22),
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
