"""US9541746B2/example-4: camera lens, 12 elements, 34.52 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 34.52 / 1.45
HALF_FIELD = 32.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (180.257, 2.5, (1.60311, 60.6)),  # 1
    (29.841, 12.15, None),
    (-114.42, 5.37, (1.80809, 22.8)),
    (-45.348, 5.4, None),
    (-29.72, 1.9, (1.84666, 23.9)),  # 5
    (-198.7, 0.2, None),
    (395.858, 6.27, (1.7725, 49.6)),
    (-44.965, 0.2, None),
    (89.406, 7.76, (1.59282, 68.6)),
    (-39.682, 0.99, None),  # 10
    (97.742, 2.92, (1.80809, 22.8)),
    (-306.412, 1.5, (1.7725, 49.6)),
    (37.061, 13.64, None),
    (0.0, 0.8, None),  # 14: stop
    (87.658, 5.04, (1.883, 40.8)),  # 15
    (-61.193, 0.2, None),
    (-189.674, 1.3, (1.51742, 52.4)),
    (26.623, 8.08, None),
    (-19.274, 1.5, (1.80809, 22.8)),
    (118.62, 5.76, (1.804, 46.6)),  # 20
    (-34.387, 0.15, None),
    (1953.952, 6.42, (1.854, 40.4)),
    (-30.384, 38.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -6.64404e-06, -3.95749e-09, 2.22647e-11, -5.40424e-14, 3.38934e-17),
    13: (0.0, 1.27812e-06, 4.18855e-09, -3.3897e-11, 1.54483e-13, -2.47188e-16),
    23: (0.0, 4.58651e-06, -3.68361e-09, 2.91151e-11, -6.69207e-14, 6.66843e-17),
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
