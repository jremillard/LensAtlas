"""US12554178B2/example-5: camera lens, 20 elements, 89.85 mm, f/3.5. RayOptics 0.9.12.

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
EPD = 89.85 / 3.5
HALF_FIELD = 13.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-45.764, 4.45, (1.90061, 37.4)),  # 1
    (48.352, 7.05, (1.84667, 23.8)),
    (95.755, 1.29, None),
    (93.722, 5.94, (1.75815, 51.7)),
    (-96.642, 0.11, None),  # 5
    (2265.562, 4.85, (1.49689, 81.6)),
    (-49.411, 0.08, None),
    (119.258, 1.9, (1.56124, 46.7)),
    (40.472, 2.17, None),
    (100.441, 1.92, (1.87539, 26.5)),  # 10
    (43.591, 5.96, (1.62831, 64)),
    (-140.854, 0.2, None),
    (44.123, 4.85, (1.81643, 46.6)),
    (-5194.885, 2.93, None),
    (0.0, 2.87, None),  # 15: stop
    (565.913, 1.85, (1.66816, 59.8)),
    (32.802, 4.08, None),
    (-93.004, 1.96, (1.69895, 30.1)),
    (42.701, 7.0, (1.92322, 18.9)),
    (-128.791, 16.88, None),  # 20
    (-81.578, 4.45, (1.85264, 23.4)),
    (73.624, 1.93, None),
    (75.367, 5.31, (1.58313, 59.4)),
    (-65.208, 5.31, None),
    (70.409, 8.58, (1.58313, 59.4)),  # 25
    (-45.942, 1.97, None),
    (-43.449, 1.91, (1.58313, 59.4)),
    (234.483, 26.95, None),
    (126.223, 4.06, (1.58682, 40.8)),
    (-133.29, 0.12, None),  # 30
    (67.398, 6.53, (1.49674, 81.6)),
    (-59.104, 1.62, (1.77332, 26.5)),
    (-297.679, 2.95, None),
    (-93.896, 3.89, (1.84664, 23.8)),
    (-42.064, 1.95, (1.79584, 48.3)),  # 35
    (69.704, 28.19, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 1.11099e-06, -7.29024e-09, 4.55355e-11, -4.80346e-14),
    24: (0.0, -4.92123e-06, -3.26667e-09, 4.29777e-11, -4.54461e-14),
    25: (0.0, 9.62743e-07, 2.46457e-09, -1.40208e-11, 3.68058e-14),
    26: (0.0, 8.94948e-07, 2.56214e-09, -1.02963e-11, 2.94297e-14),
    27: (0.0, -1.09391e-07, 1.89244e-08, -2.42908e-11, -3.62793e-14),
    28: (0.0, 5.11595e-06, 1.68284e-08, -3.73237e-11, 1.67514e-15),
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
