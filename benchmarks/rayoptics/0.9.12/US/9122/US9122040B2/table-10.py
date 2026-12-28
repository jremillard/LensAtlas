"""US9122040B2/table-10: wide-angle lens, 12 elements, 4.28 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 4.28 / 1.4
HALF_FIELD = 50.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.139, 2.747, (1.7725, 49.6)),  # 1
    (10.844, 9.343, None),
    (41.777, 2.5, (1.83481, 42.7)),
    (7.598, 2.147, None),
    (28.684, 3.662, (1.7552, 27.5)),  # 5
    (-10.352, 1.2, (1.618, 63.4)),
    (38.906, 2.414, None),
    (-8.814, 1.212, (1.92286, 20.9)),
    (-12.839, 0.05, None),
    (98.16, 3.846, (1.5168, 64.2)),  # 10
    (-10.592, 0.618, None),
    (11.336, 3.61, (1.53172, 48.8)),
    (-73.798, 1.8, None),
    (0.0, 2.275, None),  # 14: stop
    (-10.617, 0.8, (1.68893, 31.2)),  # 15
    (6.92, 2.98, (1.497, 81.6)),
    (-65.938, 0.494, None),
    (14.972, 3.851, (1.85135, 40.1)),
    (-12.112, 0.8, None),
    (27.352, 0.8, (1.90366, 31.3)),  # 20
    (6.804, 3.835, (1.48749, 70.4)),
    (-34.388, 3.5, None),
    (0.0, 1.05, (1.51633, 64.1)),
    (0.0, 2.519069, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.934e-05, -1.607e-07, 3.717e-10, 2.933e-13),
    2: (0.0, -2.946e-05, -6.468e-08, -5.532e-09, 0.0),
    18: (0.0, -2.132e-04, -3.463e-07, 2.932e-08, 0.0),
    19: (0.0, 1.445e-04, -3.011e-06, 3.533e-08, 0.0),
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
