"""US9753250B2/example-14: wide-angle lens, 12 elements, 23.5 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 23.5 / 1.45
HALF_FIELD = 45.645

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (63.793, 2.0, (1.48749, 70.23)),  # 1
    (28.394, 12.31, None),
    (54.669, 1.5, (1.497, 81.54)),
    (26.749, 11.59, None),
    (178.267, 1.5, (1.51633, 64.14)),  # 5
    (38.553, 8.91, None),
    (45.656, 7.34, (2.00069, 25.46)),
    (5488.639, 0.2, None),
    (29.144, 1.5, (1.56732, 42.82)),
    (22.332, 13.88, None),  # 10
    (-133.442, 1.5, (1.85478, 24.8)),
    (24.687, 9.52, (1.72916, 54.68)),
    (-322.375, 0.2, None),
    (43.258, 8.81, (1.72903, 54.04)),
    (-43.195, 1.0, None),  # 15
    (0.0, 4.0, None),  # 16: stop
    (218.632, 1.5, (1.58313, 59.38)),
    (30.962, 11.12, None),
    (40.906, 9.13, (1.72916, 54.68)),
    (-42.17, 0.2, None),  # 20
    (-84.057, 3.0, (1.854, 40.39)),
    (-44.627, 0.2, None),
    (-112.252, 1.5, (1.59551, 39.24)),
    (28.787, 22.07, None),
    (0.0, 2.5, (1.51633, 64.14)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.98677e-07, -6.41601e-10, -1.47571e-12),
    14: (0.0, -3.3888e-06, -8.6021e-10, 1.09677e-12),
    15: (0.0, 3.91843e-06, -3.44779e-09, 0.0),
    17: (0.0, 5.48098e-06, -2.44321e-08, 0.0),
    18: (0.0, 8.4242e-06, -2.04555e-08, -1.28267e-11),
    21: (0.0, -1.3154e-05, 2.68849e-09, -3.59054e-12),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
