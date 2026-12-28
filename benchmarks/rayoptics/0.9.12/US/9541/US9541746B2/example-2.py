"""US9541746B2/example-2: camera lens, 12 elements, 35.88 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 35.88 / 1.45
HALF_FIELD = 31.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (457.618, 2.5, (1.48749, 70.2)),  # 1
    (29.672, 13.41, None),
    (-158.058, 5.41, (1.85478, 24.8)),
    (-50.08, 6.07, None),
    (-31.714, 1.9, (1.84666, 23.9)),  # 5
    (-430.754, 0.2, None),
    (273.371, 5.58, (1.804, 46.6)),
    (-48.37, 0.2, None),
    (72.914, 8.05, (1.59282, 68.6)),
    (-41.408, 1.0, None),  # 10
    (173.58, 3.02, (1.80809, 22.8)),
    (-118.732, 1.5, (1.7725, 49.6)),
    (37.794, 11.93, None),
    (0.0, 0.8, None),  # 14: stop
    (68.19, 5.3, (1.883, 40.8)),  # 15
    (-68.441, 0.2, None),
    (-202.162, 1.3, (1.51742, 52.4)),
    (26.334, 8.05, None),
    (-20.076, 1.5, (1.80809, 22.8)),
    (148.582, 6.08, (1.804, 46.6)),  # 20
    (-31.858, 0.15, None),
    (-1146.274, 5.77, (1.854, 40.4)),
    (-33.068, 38.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -5.33449e-06, -4.93317e-09, 2.6905e-11, -7.23479e-14, 5.90834e-17),
    13: (0.0, 2.06653e-06, 6.39602e-09, -4.30461e-11, 2.02219e-13, -3.25094e-16),
    23: (0.0, 3.42517e-06, -5.40713e-09, 3.19229e-11, -7.28895e-14, 6.22738e-17),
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
