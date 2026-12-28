"""US9459431B2/example-5: wide-angle lens, 3 elements, 2.619 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -8.0
STOP = 4
EPD = 2.619 / 4
HALF_FIELD = 85.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.8638, 0.8122, (1.563907, 42.9)),  # 1
    (9.7458, 0.7683, None),
    (-79.0898, 0.941, (1.632, 23.4)),
    (0.0, 0.9983, (1.53048, 55.7)),  # 4: stop
    (-1.1172, 0.2, None),  # 5
    (-36.5727, 0.8, (1.632, 23.4)),
    (6.6137, 1.4998, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.169764, -3.55e-03, -1.55e-03, 2.73e-04, -1.17e-05, 4.44e-10),
    2: (11.05146, 6.1645e-02, -2.671e-02, 1.7441e-02, -6.44e-03, 1e-03),
    3: (-30.0, 2.97086e-01, -6.1804e-01, 5.91081e-01, -2.5029e-01, -2.11e-03),
    5: (-17.7084, -4.8344e-01, 2.07365e-01, 6.00891e-01, -1.37669e+00, 7.29e-01),
    6: (-17.4896, 2.53486e-01, -3.667e-01, 1.76832e-01, 1.9771e-02, -3.58e-02),
    7: (12.82631, 5.1465e-02, -5.884e-02, 2.0452e-02, -3.44e-03, 4.61e-05),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
sm.ifcs[-1].profile_cv = 1 / IMAGE_RADIUS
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
