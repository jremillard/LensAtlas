"""US7755854B2/example-8: miniature camera lens, 4 elements, 4.74 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.74 / 2.88
HALF_FIELD = 31.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (3.655, 1.02, (1.5318, 56)),
    (-2.318, 0.1, None),
    (7.13, 0.45, (1.607, 27)),
    (1.745, 0.65, None),  # 5
    (-5.225, 1.5, (1.5318, 56)),
    (-1.144, 0.24, None),
    (-8.592, 0.69, (1.5318, 56)),
    (1.455, 0.6, None),
    (0.0, 0.1, (1.51633, 64.1)),  # 10
    (0.0, 0.806147, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.7809, -2.7005e-02, -1.2129e-02, -1.6004e-02, 0.0, 0.0),
    3: (1.6351, 1.5981e-03, -3.4671e-03, -4.0671e-04, 0.0, 0.0),
    4: (-30.0, -6.2749e-02, 2.9073e-02, -1.4882e-03, 0.0, 0.0),
    5: (-1.9588, -4.4038e-02, 3.802e-02, -8.3151e-03, 1.0437e-03, 0.0),
    6: (5.7114, 1.4714e-02, 6.8517e-04, 9.5787e-03, -1.7064e-03, 0.0),
    7: (-3.3363, -4.9688e-02, 2.1608e-02, -4.9641e-03, 1.7453e-03, -1.6412e-04),
    8: (15.872, -4.6469e-02, 1.6093e-02, -7.5504e-04, -5.5724e-04, 9.7186e-05),
    9: (-8.2473, -5.0312e-02, 1.3549e-02, -2.5345e-03, 2.453e-04, -1.0564e-05),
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
