"""US8587875B2/example-1-2: camera lens, 7 elements, 5.15 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 5.15 / 2.7
HALF_FIELD = 38.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.872, 0.95, (1.883, 40.77)),  # 1
    (4.799, 2.3, None),
    (8.6689, 1.5, (2.0017, 20.65)),
    (14.5829, 14.6119, None),
    (0.0, -0.5, None),  # 5: stop
    (6.1113, 1.35, (1.77377, 47.18)),
    (45.9826, 0.1, None),
    (5.0297, 1.7, (1.71999, 50.24)),
    (-60.1923, 0.4, (2.0033, 28.27)),
    (3.5398, 0.57, None),  # 10
    (17.9856, 1.15, (1.65844, 50.88)),
    (-18.6844, 4.804, None),
    (19.3972, 1.5, (1.603, 65.47)),
    (-40.7488, 2.2919, None),
    (0.0, 0.21, (1.5168, 64.12)),  # 15
    (0.0, 0.29, None),
    (0.0, 0.5, (1.5168, 64.12)),
    (0.0, 0.599802, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.0543, -1.028e-05, 2.6577e-07, 0.0, 0.0),
    2: (-0.8329, 2.8789e-04, 5.7992e-06, -1.236e-07, 2.9785e-09),
    6: (-0.8209, 2.7698e-04, 2.3058e-06, 0.0, 0.0),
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
