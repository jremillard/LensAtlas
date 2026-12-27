"""US9753250B2/example-2: camera lens, 10 elements, 24 mm, f/2.09. RayOptics 0.9.12.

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
EPD = 24 / 2.09
HALF_FIELD = 44.195

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (126.45, 1.5, (1.48749, 70.23)),  # 1
    (14.179, 12.47, None),
    (-56.924, 2.35, (1.65412, 39.68)),
    (-30.474, 3.09, None),
    (-28.811, 1.5, (1.58313, 59.38)),  # 5
    (-52.699, 2.77, None),
    (-132.376, 1.5, (1.76182, 26.52)),
    (54.092, 3.88, (1.741, 52.64)),
    (-42.651, 0.15, None),
    (143.73, 4.7, (1.59282, 68.63)),  # 10
    (-23.577, 1.0, None),
    (0.0, 4.38, None),  # 12: stop
    (60.629, 1.2, (1.58313, 59.38)),
    (23.225, 7.79, None),
    (52.626, 5.67, (1.59282, 68.63)),  # 15
    (-26.806, 1.31, None),
    (306.521, 2.51, (1.8061, 40.92)),
    (-48.526, 1.5, (1.68893, 31.07)),
    (26.673, 20.23, None),
    (0.0, 2.5, (1.51633, 64.14)),  # 20
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -2.86415e-05, 4.34724e-07, -1.59795e-09),
    6: (0.0, 1e-05, 4.51856e-07, -1.41922e-09),
    13: (0.0, 7.5582e-06, -8.73422e-08, 0.0),
    14: (0.0, 1.32833e-05, -7.83359e-08, 0.0),
    17: (0.0, -1.74249e-05, 0.0, 0.0),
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
