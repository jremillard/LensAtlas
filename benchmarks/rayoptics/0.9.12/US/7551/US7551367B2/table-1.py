"""US7551367B2/table-1: camera lens, 10 elements, 24.7 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 24.7 / 1.44
HALF_FIELD = 41.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (84.241, 2.8, (1.772499, 49.6)),  # 1
    (29.0, 6.93, None),
    (89.022, 2.3, (1.754998, 52.32)),
    (32.0, 7.5, None),
    (67.193, 5.56, (1.901355, 31.55)),  # 5
    (-183.632, 4.34, None),
    (0.0, 0.72, None),
    (50.462, 1.7, (1.729157, 54.68)),
    (31.529, 8.36, None),
    (0.0, -1.0, None),  # 10
    (29.731, 7.37, (1.804, 46.57)),
    (-91.413, 0.2, None),
    (-4167.443, 1.89, (1.717362, 29.52)),
    (40.421, 9.42, None),
    (0.0, 8.18, None),  # 15: stop
    (-16.352, 1.5, (1.805181, 25.46)),
    (-1456.241, 3.01, (1.816, 46.62)),
    (-40.911, 0.15, None),
    (-250.388, 6.5, (1.618, 63.33)),
    (-24.683, 0.15, None),  # 20
    (-133.591, 5.5, (1.772499, 49.6)),
    (-30.008, 38.493863, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.0744, -2.026e-06, -2.592e-09, 1.22e-12, -4.405e-15, 0.0),
    18: (-0.086, 1.969e-05, 9.863e-09, 2.937e-11, -3.136e-13, 4.395e-16),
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
