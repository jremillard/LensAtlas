"""US12838425B2/example-1: camera lens, 14 elements, 24.72 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 24.72 / 1.44
HALF_FIELD = 37.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.181, 1.3, (1.69349, 50.8)),  # 1
    (23.707, 11.39, None),
    (-44.34, 1.21, (1.497, 81.5)),
    (38.487, 7.34, None),
    (48.142, 10.53, (1.76385, 48.5)),  # 5
    (-28.586, 1.3, (1.85478, 24.8)),
    (-70.693, 0.19, None),
    (52.079, 3.71, (2.00069, 25.5)),
    (7495.352, 1.3, None),
    (52.308, 1.29, (1.77047, 29.7)),  # 10
    (34.606, 9.12, None),
    (0.0, 9.81, None),  # 12: stop
    (-24.759, 5.63, (1.497, 81.5)),
    (-15.0, 1.0, (1.77047, 29.7)),
    (-175.025, 0.59, None),  # 15
    (63.764, 7.59, (1.497, 81.5)),
    (-27.632, 1.1, None),
    (67.63, 7.39, (1.804, 46.5)),
    (-47.978, 2.0, None),
    (181.048, 7.22, (1.95375, 32.3)),  # 20
    (-34.114, 1.25, (1.77047, 29.7)),
    (54.736, 4.74, None),
    (-71.318, 1.19, (1.65412, 39.7)),
    (138.028, 2.75, (1.92286, 20.9)),
    (-500.035, 15.2, None),  # 25
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -5.65304e-06, 5.53536e-09, -3.00386e-11, 9.16452e-14, -2.01097e-16),
    19: (0.0, 6.31684e-06, 4.5168e-09, -2.25389e-11, 9.25935e-14, -1.87097e-16),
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
# From surface 25, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[24:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
