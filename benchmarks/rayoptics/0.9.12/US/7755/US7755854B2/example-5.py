"""US7755854B2/example-5: miniature camera lens, 4 elements, 4.72 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 4.72 / 2.88
HALF_FIELD = 31.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (3.822, 1.06, (1.5318, 56)),
    (-2.071, 0.1, None),
    (-29.044, 0.63, (1.583, 30)),
    (2.04, 0.68, None),  # 5
    (-7.149, 1.26, (1.5318, 56)),
    (-1.227, 0.38, None),
    (-7.023, 0.68, (1.5318, 56)),
    (1.627, 0.6, None),
    (0.0, 0.1, (1.51633, 64.1)),  # 10
    (0.0, 0.662063, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.4949, -2.7265e-02, -8.0901e-03, -1.8398e-02, 0.0, 0.0),
    3: (1.2544, 1.9408e-02, -3.1462e-03, -1.2257e-03, 0.0, 0.0),
    4: (-30.0, -4.211e-02, 2.6408e-02, -6.5263e-03, 0.0, 0.0),
    5: (-1.3795, -4.0606e-02, 3.2862e-02, -8.6644e-03, 5.3612e-04, 0.0),
    6: (12.365, 8.7935e-04, -4.2756e-03, 8.6776e-03, -1.3188e-03, 0.0),
    7: (-3.1998, -5.8806e-02, 2.0091e-02, -5.2578e-03, 1.4915e-03, -1.0283e-04),
    8: (10.446, -5.2947e-02, 2.0092e-02, -1.2725e-03, -6.685e-04, 1.1134e-04),
    9: (-8.5214, -5.1091e-02, 1.4225e-02, -2.6284e-03, 2.4652e-04, -1.0162e-05),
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
