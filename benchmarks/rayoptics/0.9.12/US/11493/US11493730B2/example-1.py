"""US11493730B2/example-1: camera lens, 16 elements, 24 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 24 / 1.4
HALF_FIELD = 42.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (59.322, 2.43, (2.0033, 28.3)),  # 1
    (29.96, 7.03, None),
    (65.214, 5.11, (2.0033, 28.3)),
    (57437.58, 0.1, None),
    (279.951, 2.0, (1.497, 81.5)),  # 5
    (21.819, 13.69, None),
    (104.64, 3.3, (2.0033, 28.3)),
    (-84.046, 0.1, None),
    (-123.59, 1.35, (1.58913, 61.1)),
    (49.294, 5.4, None),  # 10
    (-28.05, 1.35, (1.53172, 48.8)),
    (40.947, 6.62, (1.83481, 42.7)),
    (-40.305, 4.26, None),
    (311.122, 1.35, (1.963, 24.1)),
    (25.966, 7.31, (1.6779, 55.3)),  # 15
    (-66.718, 0.5, None),
    (0.0, 9.65, None),  # 17: stop
    (35.178, 8.0, (1.755, 52.3)),
    (-111.684, 0.5, None),
    (-296.741, 1.35, (1.69895, 30.1)),  # 20
    (29.204, 4.91, None),
    (40.211, 4.44, (1.80518, 25.4)),
    (-172.747, 0.1, None),
    (86.897, 3.16, (1.43875, 94.7)),
    (-124.943, 0.1, None),  # 25
    (52.038, 1.35, (1.8081, 22.8)),
    (26.285, 0.81, None),
    (31.167, 2.88, (1.43875, 94.7)),
    (69.698, 4.5, None),
    (-57.029, 1.35, (1.854, 40.4)),  # 30
    (-231.103, 15.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.29359e-06, 7.9842e-09, -4.26039e-12),
    30: (0.0, -1.86747e-05, -1.50666e-08, -4.55141e-11),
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
