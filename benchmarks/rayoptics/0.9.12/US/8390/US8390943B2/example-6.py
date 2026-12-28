"""US8390943B2/example-6: camera lens, 8 elements, 18.35 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 18.35 / 2.89
HALF_FIELD = 33.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.46, 0.95, (1.53071, 55.67)),  # 1
    (8.762, 1.4, None),
    (27.091, 2.48, (1.834, 37.16)),
    (-27.931, 0.68, (1.48749, 70.23)),
    (100.8, 1.82, None),  # 5
    (0.0, 4.42, None),  # 6: stop
    (-13.489, 0.82, (1.84, 24)),
    (162.565, 0.59, None),
    (-250.212, 5.13, (1.741, 52.64)),
    (-10.79, 0.51, None),  # 10
    (31.744, 4.62, (1.7432, 49.34)),
    (-37.928, 1.4, None),
    (-238.328, 1.0, (1.51633, 64.14)),
    (-55.574, 1.68, (1.76182, 26.52)),
    (68.111, 13.38, None),  # 15
    (0.0, 4.05, (1.51633, 64.14)),
    (0.0, 2.07, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.159, 4.56502e-05, -1.39874e-09, 2.74264e-11),
    2: (0.273, 3.93049e-05, 1.98347e-10, -2.83272e-10),
    11: (-0.01, -2.82264e-05, 9.40616e-10, 2.10448e-09),
    12: (0.382, -7.58543e-06, -1.43213e-07, 3.02164e-09),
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
