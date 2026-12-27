"""US9958656B2/example-11: wide-angle lens, 15 elements, 7.14 mm, f/2.89. RayOptics 0.9.12.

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
EPD = 7.14 / 2.89
HALF_FIELD = 56.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.633, 2.0, (1.816, 46.62)),  # 1
    (28.815, 7.1, None),
    (31.077, 2.0, (1.6935, 53.21)),
    (12.118, 11.4, None),
    (714.895, 1.2, (1.43875, 94.93)),  # 5
    (19.746, 5.0, None),
    (43.962, 3.5, (2.001, 29.13)),
    (430.433, 2.6, None),
    (130.145, 1.2, (1.43875, 94.93)),
    (24.661, 25.21, None),  # 10
    (36.864, 2.3, (1.804, 46.57)),
    (-107.817, 5.29, None),
    (-37.881, 0.92, (2.001, 29.13)),
    (-77.92, 3.91, None),
    (19.671, 1.7, (1.59201, 67.02)),  # 15
    (56.788, 1.5, None),
    (0.0, 1.5, None),  # 17: stop
    (42.101, 2.3, (1.497, 81.54)),
    (-21.523, 0.7, None),
    (-21.051, 0.8, (1.7725, 49.6)),  # 20
    (-62.35, 1.5, None),
    (101.707, 0.8, (1.883, 40.76)),
    (15.742, 2.86, (1.43875, 94.93)),
    (-33.587, 0.7, None),
    (23.075, 1.78, (1.43875, 94.93)),  # 25
    (569.324, 1.49, None),
    (-16.29, 0.8, (1.64, 60.08)),
    (-186.188, 1.37, None),
    (55.335, 3.5, (1.59201, 67.02)),
    (-21.314, 15.05, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.11237e-05, 1.55779e-08, -1.38951e-11, 0.0),
    4: (-0.811, -2.87459e-05, -4.47774e-08, 0.0, 0.0),
    30: (0.0, 6.40511e-05, -2.20568e-07, 2.90093e-09, -1.37751e-11),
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
