"""US11385445B2/example-5: wide-angle lens, 5 elements, 4.864 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 4.864 / 1.6
HALF_FIELD = 70.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.5, 2.0, (1.80998, 40.9)),  # 1
    (2.8965, 2.2125, None),
    (-7.4988, 3.5, (1.68893, 31.1)),
    (-6.6823, 2.5415, None),
    (0.0, 1.2288, None),  # 5: stop
    (6.4535, 5.92, (1.618, 63.4)),
    (-7.6283, 0.5249, None),
    (-5.6361, 0.7, (1.94595, 18)),
    (-13.7732, 0.1, None),
    (8.1272, 2.98, (1.55332, 71.7)),  # 10
    (-64.9282, 0.0, None),
    (0.0, 0.35, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 4.4536, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.51226, -2.28839e-03, -3.4089e-05, 1.3548e-06, 2.75491e-07, -1.32212e-08, 1.50706e-10, 7.58102e-13),
    2: (-1.88114, 1.6289e-04, -1.29822e-04, -9.67276e-05, 2.72875e-05, -3.36511e-06, 2.1077e-07, -5.23405e-09),
    3: (5.25768, 2.62842e-04, -7.40198e-05, -9.14113e-06, 2.3824e-06, -3.90622e-07, 4.71993e-08, 5.86261e-10),
    4: (0.578423, -1.79093e-04, -3.71561e-05, 4.15986e-06, -4.16228e-07, 2.80913e-08, 4.43208e-11, -5.92285e-11),
    10: (-1.51749, -5.3747e-04, -2.3931e-05, -4.98789e-07, -1.13123e-07, -1.32934e-08, 2.33847e-09, -7.45804e-11),
    11: (0.0, -6.77686e-06, -4.47534e-05, -2.24638e-07, -2.76113e-08, 6.32425e-09, -3.71674e-10, 2.01747e-11),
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
