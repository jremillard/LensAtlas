"""US10698183B2/table-1: wide-angle lens, 7 elements, 5.084 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.084 / 1.6
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.41, 2.035, (1.77377, 47.2)),  # 1
    (2.977, 2.578, None),
    (-5.951, 2.692, (1.94595, 18)),
    (-8.304, -0.147, None),
    (0.0, 0.924, None),  # 5: stop
    (-171.308, 3.213, (1.95375, 32.3)),
    (-16.528, 2.04, None),
    (0.0, 0.0, None),
    (9.513, 4.003, (1.4971, 81.6)),
    (-9.384, 0.421, None),  # 10
    (-2181.88, 0.632, (1.84666, 23.8)),
    (8.197, 3.42, (1.4971, 81.6)),
    (-13.609, 0.696, None),
    (0.0, 0.696, None),
    (9.497, 2.518, (1.55332, 71.7)),  # 15
    (15.535, 3.987, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.0806, -2.06833e-03, -4.36869e-06, 2.17249e-06, -6.56251e-08, 6.41029e-10),
    2: (-1.0194, -1.16774e-03, 6.15473e-05, 1.41572e-05, -1.38215e-06, 1.49751e-07),
    9: (0.0, -1.81955e-04, 1.60216e-05, -6.77504e-07, 4.61939e-08, -7.68142e-10),
    10: (0.0, 4.88626e-04, 1.68242e-05, -3.1569e-07, 2.11008e-08, 1.83136e-10),
    15: (0.0, -7.90661e-04, 2.45188e-05, -1.29056e-06, 4.19311e-08, -1.79442e-10),
    16: (0.0, -1.78618e-03, 4.00672e-05, -7.98307e-07, 6.76882e-09, 7.25306e-10),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
