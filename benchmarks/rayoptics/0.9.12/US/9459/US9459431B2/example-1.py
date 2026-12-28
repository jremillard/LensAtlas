"""US9459431B2/example-1: wide-angle lens, 3 elements, 1.986 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -7.4069
STOP = 4
EPD = 1.986 / 4
HALF_FIELD = 85.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.8058, 0.8, (1.53048, 55.7)),  # 1
    (1.3, 1.0015, None),
    (2.3852, 0.8, (1.53048, 55.7)),
    (0.0, 1.0918, (1.53048, 55.7)),  # 4: stop
    (-0.8636, 0.2, None),  # 5
    (-12.9751, 0.8, (1.632, 23.4)),
    (2.4223, 1.453, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.25796, -5.76e-03, -1.2e-03, 2.64e-04, -1.37e-05, 8.96e-08),
    2: (-0.47418, 5.0212e-02, -1.2986e-01, 6.7469e-02, -1.591e-02, 1.69e-03),
    3: (-0.24297, -1.6797e-01, 8.9188e-02, -9.329e-02, 2.945e-03, 3.24e-12),
    5: (-3.30019, -2.5941e-01, -9.566e-02, 6.61748e-01, -4.1825e-01, 1.87e-11),
    6: (-30.0, 2.4971e-02, -1.3365e-01, 1.32045e-01, -4.418e-02, 2.02e-03),
    7: (-17.605, 6.82e-04, -1.99e-02, 8.264e-03, -1.45e-03, 5.59e-05),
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
