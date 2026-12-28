"""US12535653B2/table-15: camera lens, 6 elements, 6.541 mm. RayOptics 0.9.12.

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
EPD = 6.541 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.0106, 1.2, (1.52, 64.21)),  # 1
    (4.6823, 4.164, None),
    (-6.212, 5.2857, (1.88, 39.23)),
    (-7.3464, 1.0524, None),
    (0.0, -0.8, None),  # 5: stop
    (8.0464, 3.5659, (1.62, 63.44)),
    (-33.7204, 0.6226, None),
    (17.4473, 2.5, (1.85, 23.79)),
    (4.1592, 4.5244, (1.5, 81.59)),
    (-75.0, 1.1151, None),  # 10
    (98.0, 1.9857, (1.68, 31.09)),
    (-86.0, 0.4, None),
    (0.0, 0.55, (1.52, 64.21)),
    (0.0, 1.7086, None),
    (0.0, 0.5, (1.52, 64.21)),  # 15
    (0.0, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.7485, 3.0707e-04, 1.9789e-05, 3.6955e-07, 7.2954e-08, 1.7549e-09, -2.3718e-10, 1.0165e-11),
    4: (-0.3659, 8.4171e-05, 2.1687e-05, -2.007e-06, 1.3099e-07, -4.7212e-09, 9.4125e-11, -8.1406e-13),
    6: (-0.3621, -2.7111e-04, 4.9174e-05, -7.676e-06, 8.1391e-07, -5.2065e-08, 1.8475e-09, -2.7109e-11),
    7: (13.1555, -7.7e-04, 3.5107e-05, -1.6375e-06, 1.7813e-07, -1.3856e-08, 6.3232e-10, -1.1174e-11),
    11: (52.2501, -3.1051e-03, -4.1085e-05, -1.465e-06, -4.5232e-07, 7.6e-08, -4.8543e-09, 9.7846e-11),
    12: (14.238, -2.1774e-03, -2.3236e-04, 4.4864e-05, -5.0794e-06, 3.2486e-07, -1.0883e-08, 1.4665e-10),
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
# From surface 12, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
