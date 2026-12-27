"""US8107175B2/example-3: camera lens, 5 elements, 18.7 mm, f/2.83. RayOptics 0.9.12.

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
EPD = 18.7 / 2.83
HALF_FIELD = 38.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.2149, 1.6, (1.62263, 58.16)),  # 1
    (8.2339, 13.9292, None),
    (15.7751, 3.0, (1.804, 46.58)),
    (-219.6134, 3.8908, None),
    (0.0, 2.7, None),  # 5: stop
    (-42.2996, 1.0, (1.68893, 31.07)),
    (9.6361, 3.5, (1.58913, 61.25)),
    (-20.3174, 8.6025, None),
    (81.0967, 1.93, (1.713, 53.88)),
    (-597.7366, 18.018471, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4013, 1.3658e-05, 1.6424e-07, -7.4563e-10, -2.8154e-12),
    8: (0.0, 1.0612e-04, 2.1756e-07, 2.7582e-08, -2.7836e-10),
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
