"""US8854747B2/example-1: camera lens, 7 elements, 21.78 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 21.78 / 2.05
HALF_FIELD = 32.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-30.023, 0.7, (1.51742, 52.4)),  # 1
    (12.543, 0.93, None),
    (14.331, 3.26, (1.83481, 42.7)),
    (-61.934, 1.94, None),
    (0.0, 3.14, None),  # 5: stop
    (19.402, 3.98, (1.883, 40.8)),
    (-10.941, 0.8, (1.78472, 25.7)),
    (19.741, 3.26, None),
    (-8.483, 0.8, (1.62588, 35.7)),
    (-247.157, 0.25, None),  # 10
    (59.414, 5.6, (1.883, 40.8)),
    (-15.716, 0.15, None),
    (-65.386, 2.32, (1.58313, 59.4)),
    (-26.414, 14.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -1.06417e-04, -2.68284e-07, -5.69512e-09, -5.83577e-14, -4.69051e-14),
    14: (0.0, 6.63637e-06, -1.81488e-07, -8.38345e-10, -2.73326e-12, 3.03992e-14),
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
