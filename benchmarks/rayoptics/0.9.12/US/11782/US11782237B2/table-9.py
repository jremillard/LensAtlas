"""US11782237B2/table-9: camera lens, 6 elements, 12.312 mm, f/2.37. RayOptics 0.9.12.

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
EPD = 12.312 / 2.37
HALF_FIELD = 31.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -3.263, None),  # 1: stop
    (9.245, 0.882, (1.5444, 55.82)),
    (-5.95, 0.03, None),
    (13.458, 0.365, (1.64, 23.54)),
    (7.234, 0.187, None),  # 5
    (-6.008, 0.51, (1.5444, 55.82)),
    (-1207.698, 0.281, None),
    (-147.232, 0.324, (1.64, 23.54)),
    (24.92, 0.587, None),
    (6.953, 0.95, (1.5444, 55.82)),  # 10
    (-20.511, 6.2, None),
    (-16.92, 2.368, (1.5444, 55.82)),
    (9.972, 1.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-6.4001, -3.5574e-03, -2.4809e-04, -1.2552e-04, 2.6197e-05, 4.1476e-06, -3.4002e-06, 7.189e-07, -6.9008e-08, 2.5927e-09),
    3: (-1.9552, 5.0884e-03, -3.8071e-04, -2.141e-04, 5.6209e-05, -7.7899e-06, 2.9815e-07, 8.8736e-08, -1.4564e-08, 6.9566e-10),
    4: (-99.0, -8.5688e-03, -2.2825e-03, 2.1393e-03, -9.5743e-04, 2.4655e-04, -3.6352e-05, 2.971e-06, -1.1813e-07, 1.4694e-09),
    5: (-19.422, -6.9784e-03, -2.9506e-03, 2.2026e-03, -8.939e-04, 2.3996e-04, -4.048e-05, 4.0997e-06, -2.2763e-07, 5.3317e-09),
    6: (-1.0581, 3.6713e-02, -9.8227e-03, 2.8193e-03, -6.0581e-04, 1.0959e-04, -1.7844e-05, 2.1905e-06, -1.6122e-07, 5.1595e-09),
    7: (-105.0, 1.5815e-02, -4.727e-03, 1.2059e-03, -2.064e-04, 2.4855e-05, -2.2965e-06, 1.0643e-07, 0.0, 0.0),
    8: (-92.485, -1.7411e-02, 1.1432e-02, -3.4633e-03, 7.0205e-04, -8.9953e-05, 6.3927e-06, -1.8765e-07, 0.0, 0.0),
    9: (-34.351, -2.0469e-02, 1.193e-02, -3.4514e-03, 6.9658e-04, -9.4953e-05, 7.7224e-06, -2.7344e-07, 0.0, 0.0),
    10: (3.7447, -9.6295e-03, 2.4079e-03, -4.6264e-04, 7.6337e-05, -9.2167e-06, 7.2787e-07, -3.1844e-08, 3.5195e-10, -2.6705e-20),
    11: (19.716, 1.5377e-03, 1.2046e-04, 1.1981e-04, -2.3543e-05, 3.4615e-06, -2.3793e-07, 4.6188e-09, 0.0, 0.0),
    12: (4.8636, -3.5799e-03, 1.1253e-04, -4.4452e-06, 2.7116e-07, -9.7174e-09, 2.5625e-10, -3.4915e-12, 0.0, 0.0),
    13: (-6.7531, -2.1525e-03, 1.0434e-04, -4.9954e-06, 2.0226e-07, -6.5265e-09, 1.5478e-10, -2.4595e-12, 2.3185e-14, -9.7287e-17),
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
