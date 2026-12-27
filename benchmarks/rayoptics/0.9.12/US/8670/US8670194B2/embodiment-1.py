"""US8670194B2/embodiment-1: camera lens, 7 elements, 14.546 mm, f/2.52. RayOptics 0.9.12.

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
EPD = 14.546 / 2.52
HALF_FIELD = 37.8597

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (150.1369, 0.7, (1.58332, 59.1)),  # 1
    (9.1393, 1.5825, None),
    (14.9173, 1.73, (1.91082, 35.2)),
    (408.0238, 1.863, None),
    (0.0, 3.2838, None),  # 5: stop
    (0.0, 1.6496, None),
    (-5.7312, 0.5, (1.84666, 23.8)),
    (-35.0, 0.01, (1.56732, 42.8)),
    (-35.0, 2.83, (1.883, 40.8)),
    (-8.3519, 0.2, None),  # 10
    (25.0833, 4.58, (1.5825, 59.4)),
    (-10.86, 1.45, None),
    (-611.6969, 0.8, (1.684, 31.3)),
    (44.6801, 16.139818, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.85e-05, 1.82e-06, -9.53e-08, 1.88e-09, -1.12e-11),
    2: (0.0, -1.3e-04, -6.84e-07, -3.09e-08, -2.92e-09, 9.26e-11),
    11: (0.0, -1.88e-05, -7.59e-07, 2.03e-08, -1.45e-10, 0.0),
    12: (0.0, 2.69e-04, -4.5e-06, 1.05e-07, -1.05e-09, 4.67e-12),
    14: (0.0, -9.05e-05, 4.19e-06, -8.41e-08, 9.16e-10, -4.09e-12),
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
