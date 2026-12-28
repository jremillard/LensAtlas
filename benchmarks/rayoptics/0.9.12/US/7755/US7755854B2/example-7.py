"""US7755854B2/example-7: miniature camera lens, 4 elements, 5.7 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 5.7 / 2.88
HALF_FIELD = 31.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (1.848, 1.14, (1.48749, 70.2)),
    (-95.262, 0.07, None),
    (5.46, 0.4, (1.80518, 25.4)),
    (2.713, 0.92, None),  # 5
    (-4.199, 1.1, (1.58144, 40.7)),
    (-1.479, 0.32, None),
    (-7.764, 0.65, (1.65844, 50.9)),
    (2.299, 0.8, None),
    (0.0, 0.1, (1.51633, 64.1)),  # 10
    (0.0, 0.675212, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.57963, 9.623e-03, 1.9383e-03, -1.2265e-03, 0.0, 0.0),
    3: (30.0, -1.2157e-02, -2.2137e-02, 7.6278e-03, 0.0, 0.0),
    4: (1.6854, -1.919e-02, -2.8386e-02, 1.4211e-02, 0.0, 0.0),
    5: (3.3087, -1.4988e-02, -2.1312e-02, 8.5266e-03, 2.4378e-04, 0.0),
    6: (6.8376, 1.5303e-02, -2.1428e-02, 1.2302e-02, -3.4621e-03, 0.0),
    7: (-4.166, -3.7059e-02, 8.5494e-03, -2.7896e-03, 1.6277e-03, -2.6575e-04),
    8: (3.5029, -5.377e-02, 9.6295e-03, 9.4074e-04, -3.1205e-04, 1.8359e-05),
    9: (-15.717, -4.7803e-02, 9.9122e-03, -1.5566e-03, 1.337e-04, -4.618e-06),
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
