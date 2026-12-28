"""US9459431B2/example-6: wide-angle lens, 3 elements, 2.044 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -31.309
STOP = 4
EPD = 2.044 / 4
HALF_FIELD = 85.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.809, 0.8, (1.53048, 55.7)),  # 1
    (1.971, 0.639, None),
    (4.274, 0.8, (1.632, 23.4)),
    (0.0, 1.561, (1.53048, 55.7)),  # 4: stop
    (-1.013, 0.2, None),  # 5
    (2.722, 0.8, (1.632, 23.4)),
    (1.276, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-21.881, -8.0722e-04, -9.6168e-04, 2.8488e-04, -1.7882e-05, -2.8835e-07),
    2: (-0.733, -4.2166e-04, -1.1618e-01, 9.015e-02, -2.956e-02, 3.5666e-03),
    3: (11.417, -1.8083e-01, 2.7486e-03, 6.475e-02, -1.7373e-02, -7.9106e-02),
    5: (-3.134, -3.1408e-01, 3.896e-01, -4.7998e-01, 3.8449e-01, -1.2006e-01),
    6: (-29.7866, 4.4035e-02, -1.1134e-01, 8.5438e-02, -2.9855e-02, 3.7576e-03),
    7: (-4.1415, -2.7543e-02, -3.7997e-03, 5.6178e-03, -1.6327e-03, 1.3315e-04),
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
