"""US7755854B2/example-11: miniature camera lens, 4 elements, 3.99 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 3.99 / 2.88
HALF_FIELD = 29.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (4.437, 0.91, (1.5318, 56)),
    (-1.692, 0.1, None),
    (3.332, 0.4, (1.607, 27)),
    (1.402, 0.76, None),  # 5
    (-1.893, 0.78, (1.5318, 56)),
    (-0.824, 0.23, None),
    (-9.459, 0.5, (1.5318, 56)),
    (1.002, 0.4, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (3.06963, -9.09842e-02, -4.26341e-02, -2.68432e-02, 0.0, 0.0),
    3: (0.295776, -3.40268e-03, 1.56994e-02, -2.96831e-02, 0.0, 0.0),
    4: (1.69798, -5.15699e-02, 1.03182e-01, -3.84753e-02, 0.0, 0.0),
    5: (-1.0431, -4.20513e-02, 6.30603e-02, 4.04641e-02, -3.51919e-02, 0.0),
    6: (-6.65112, -3.67947e-03, 1.85963e-02, 1.83005e-02, -6.7512e-03, 0.0),
    7: (-3.43373, -5.05171e-02, 6.73357e-02, -1.29721e-02, 2.40539e-03, -6.08799e-04),
    8: (28.5728, -3.92915e-02, 1.43897e-02, 4.16282e-03, -5.21667e-03, 1.1766e-03),
    9: (-9.7156, -9.80937e-02, 4.07515e-02, -1.18892e-02, 1.57302e-03, -8.8919e-05),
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
