"""US8670194B2/embodiment-3: camera lens, 7 elements, 14.55 mm, f/2.58. RayOptics 0.9.12.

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
EPD = 14.55 / 2.58
HALF_FIELD = 37.1364

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-303.9249, 0.7, (1.58332, 59.1)),  # 1
    (12.886, 2.3494, None),
    (21.6731, 1.4707, (1.90366, 31.3)),
    (-106.2927, 1.3518, None),
    (0.0, 3.4635, None),  # 5: stop
    (0.0, 1.7437, None),
    (-5.5674, 0.5, (1.75211, 25)),
    (-48.0086, 0.01, (1.56732, 42.8)),
    (-48.0086, 2.8178, (1.8042, 46.5)),
    (-8.6014, 0.2, None),  # 10
    (35.4273, 4.3, (1.66547, 55.2)),
    (-10.8174, 1.6, None),
    (244.8346, 0.8, (1.684, 31.3)),
    (30.3014, 15.872619, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.18e-05, -6.56e-06, 2.59e-07, -5.38e-09, 4.54e-11),
    2: (0.0, 3.56e-05, -1.33e-05, 6.63e-07, -1.85e-08, 2.11e-10),
    11: (0.0, -2.67e-05, -5.47e-07, 1.31e-08, -7.08e-11, 0.0),
    12: (0.0, 2.16e-04, -3.18e-06, 7.85e-08, -8.44e-10, 4.55e-12),
    14: (0.0, -7.15e-05, 3.59e-06, -7.29e-08, 7.96e-10, -3.52e-12),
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
