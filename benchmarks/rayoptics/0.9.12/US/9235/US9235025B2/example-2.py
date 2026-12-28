"""US9235025B2/example-2: camera lens, 12 elements, 35.88 mm, f/1.45. RayOptics 0.9.12.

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
    (165.189, 2.5, (1.72916, 54.7)),  # 1
    (35.993, 9.16, None),
    (-196.245, 4.4, (1.84666, 23.9)),
    (-61.179, 10.52, None),
    (-30.643, 1.9, (1.80809, 22.8)),  # 5
    (-402.16, 0.2, None),
    (136.859, 6.8, (1.854, 40.4)),
    (-48.859, 0.2, None),
    (109.645, 5.82, (1.72916, 54.7)),
    (-51.807, 0.9, None),  # 10
    (187.717, 2.4, (1.80809, 22.8)),
    (-185.275, 1.5, (1.7725, 49.6)),
    (40.799, 13.91, None),
    (0.0, 0.8, None),  # 14: stop
    (73.09, 5.24, (1.83481, 42.7)),  # 15
    (-60.391, 1.3, (1.51742, 52.4)),
    (29.107, 7.48, None),
    (-23.041, 1.5, (1.80809, 22.8)),
    (154.263, 6.01, (1.883, 40.8)),
    (-32.463, 0.15, None),  # 20
    (326.57, 5.45, (1.7725, 49.6)),
    (-38.496, 38.77, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -5.21875e-06, 5.13741e-09, -2.05161e-11, 4.53067e-14, -4.0228e-17),
    13: (0.0, 1.91423e-06, 1.73656e-08, -8.83548e-11, 2.38442e-13, -1.93864e-16),
    22: (0.0, 2.93084e-06, -9.04798e-09, 7.06725e-11, -2.46566e-13, 3.02917e-16),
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
