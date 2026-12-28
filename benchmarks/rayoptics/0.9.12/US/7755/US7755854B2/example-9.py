"""US7755854B2/example-9: miniature camera lens, 4 elements, 5.21 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.21 / 2.88
HALF_FIELD = 34.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.994, 1.29, (1.58913, 61.2)),
    (-1.984, 0.07, None),
    (-4.182, 0.5, (1.68893, 31.2)),
    (3.676, 0.65, None),  # 5
    (-3.384, 1.25, (1.5318, 56)),
    (-1.235, 0.25, None),
    (-10.853, 0.78, (1.5318, 56)),
    (1.635, 0.6, None),
    (0.0, 0.1, (1.51633, 64.1)),  # 10
    (0.0, 0.922669, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.7618, -1.4002e-02, -3.4891e-03, -1.7409e-02, 0.0, 0.0),
    3: (0.70399, 1.6653e-02, -3.0379e-03, 8.2145e-04, 0.0, 0.0),
    4: (-6.389, -3.735e-02, 1.9581e-02, 3.8107e-03, 0.0, 0.0),
    5: (-3.1997, -2.1605e-02, 2.0153e-02, -7.9627e-03, 2.5058e-03, 0.0),
    6: (5.0346, 8.9349e-03, -1.2774e-03, 4.2654e-03, -2.3224e-03, 0.0),
    7: (-3.106, -3.0042e-02, 8.2299e-03, -2.7943e-04, 4.2113e-04, -5.6549e-05),
    8: (8.5628, -2.504e-02, 5.0453e-03, 6.1929e-05, -6.0888e-05, 3.3656e-06),
    9: (-8.962, -2.8208e-02, 4.2876e-03, -5.4084e-04, 3.4845e-05, -8.597e-07),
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
