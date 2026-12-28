"""US9261682B2/example-1: camera lens, 16 elements, 40.8 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 40.8 / 2.88
HALF_FIELD = 14.775

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (161.8625, 4.385, (1.48749, 70.23)),  # 1
    (-939.1645, 0.15, None),
    (73.772, 5.204, (1.497, 81.54)),
    (252.3629, 0.15, None),
    (76.4145, 2.5, (1.8, 29.84)),  # 5
    (47.9471, 1.555, None),
    (49.2297, 6.796, (1.497, 81.54)),
    (315.686, 1.0, None),
    (208.6397, 5.191, (1.91082, 35.25)),
    (-42.8331, 1.6, (1.697, 48.52)),  # 10
    (25.0886, 2.709, (1.92286, 18.9)),
    (32.7854, 4.591, None),
    (-36.2846, 1.5, (1.83481, 42.71)),
    (135.2384, 39.858, None),
    (0.0, 1.25, None),  # 15: stop
    (29.9169, 4.096, (1.7432, 49.29)),
    (-9370.4409, 3.777, None),
    (39.8922, 5.573, (1.43875, 94.93)),
    (-32.629, 0.15, None),
    (84.7715, 1.4, (1.90366, 31.32)),  # 20
    (18.6481, 3.264, None),
    (48.7115, 3.498, (1.497, 81.54)),
    (-63.3717, 0.15, None),
    (24.4196, 3.565, (1.58313, 59.38)),
    (536.4898, 2.5, None),  # 25
    (-128.6809, 1.2, (1.7432, 49.29)),
    (16.0684, 6.127, None),
    (-137.3219, 1.2, (1.48749, 70.23)),
    (63.8881, 3.179, None),
    (56.6262, 4.565, (1.762, 40.1)),  # 30
    (-41.8597, 25.763, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 9.1265e-06, 4.0231e-08, 1.1599e-10),
    17: (0.0, 3.2233e-05, 5.2116e-08, 1.5473e-10),
    24: (0.0, 6.4394e-06, 1.5321e-08, 0.0),
    25: (0.0, -1.0054e-05, -3.1844e-09, 0.0),
    27: (-0.8643, 8.3394e-06, -5.1963e-09, 0.0),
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
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[30:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
