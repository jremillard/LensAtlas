"""US11971607B2/example-1: camera lens, 17 elements, 34 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 34 / 1.24
HALF_FIELD = 32.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (125.457, 3.0, (1.58313, 59.4)),  # 1
    (26.747, 19.23, None),
    (-46.592, 1.9, (1.66565, 35.6)),
    (110.744, 8.76, (2.0509, 26.9)),
    (-64.565, 3.12, None),  # 5
    (-41.338, 2.0, (1.85478, 24.8)),
    (-82.81, 0.2, None),
    (144.476, 12.92, (1.76385, 48.5)),
    (-40.675, 2.0, (1.85478, 24.8)),
    (-64.396, 8.73, None),  # 10
    (58.201, 5.82, (1.95375, 32.3)),
    (685.542, 0.15, None),
    (39.004, 9.23, (1.43875, 94.7)),
    (-124.064, 1.7, (1.738, 32.3)),
    (27.192, 7.61, None),  # 15
    (0.0, 7.49, None),  # 16: stop
    (-34.76, 5.52, (1.43875, 94.7)),
    (-19.548, 1.4, (1.72047, 34.7)),
    (-114.254, 0.2, None),
    (77.625, 8.92, (1.43875, 94.7)),  # 20
    (-34.513, 0.2, None),
    (170.198, 6.4, (1.85135, 40.1)),
    (-58.632, 1.2, None),
    (66.386, 4.84, (1.95375, 32.3)),
    (-497.27, 1.7, (1.6134, 44.3)),  # 25
    (31.64, 3.76, None),
    (71.096, 8.3, (1.43875, 94.7)),
    (-45.403, 1.6, (1.72047, 34.7)),
    (2329.439, 17.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.0045e-06, -1.32033e-09, -8.45871e-12, 1.57614e-14, -2.16397e-17),
    22: (0.0, -4.34292e-06, 5.62945e-10, -2.8061e-12, 2.56213e-15, -2.64844e-18),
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
