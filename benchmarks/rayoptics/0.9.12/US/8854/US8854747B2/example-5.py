"""US8854747B2/example-5: camera lens, 7 elements, 21.74 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 21.74 / 2.05
HALF_FIELD = 32.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-32.349, 0.7, (1.54072, 47.2)),  # 1
    (12.824, 0.74, None),
    (14.509, 3.23, (1.83481, 42.7)),
    (-61.041, 2.34, None),
    (0.0, 2.73, None),  # 5: stop
    (19.039, 4.51, (1.883, 40.8)),
    (-9.15, 0.8, (1.8, 29.8)),
    (21.457, 2.81, None),
    (-8.943, 0.8, (1.69895, 30.1)),
    (392.242, 0.25, None),  # 10
    (64.175, 5.64, (1.883, 40.8)),
    (-15.386, 0.15, None),
    (522.487, 2.31, (1.6779, 54.9)),
    (-42.132, 14.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -6.04522e-05, -9.02142e-07, -6.96193e-09, -2.09444e-12, -1.97549e-13),
    14: (0.0, 2.59992e-05, -8.76082e-07, -2.47619e-09, -7.12892e-12, 1.25532e-13),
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
