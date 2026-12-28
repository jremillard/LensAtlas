"""US9459431B2/example-2: wide-angle lens, 3 elements, 2.086 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -8.3306
STOP = 4
EPD = 2.086 / 4
HALF_FIELD = 85.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.1841, 0.8, (1.53048, 55.7)),  # 1
    (1.3, 0.8543, None),
    (3.1221, 0.8, (1.53048, 55.7)),
    (0.0, 1.894, (1.53048, 55.7)),  # 4: stop
    (-0.3577, 0.2, None),  # 5
    (-0.4501, 0.8, (1.632, 23.4)),
    (5.4937, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.37474, -5.77e-03, -1.23e-03, 3.01e-04, -1.23e-05, -2.12e-07),
    2: (-0.64061, -7.287e-02, -5.18e-02, 4.3297e-02, -8.81e-03, 7.86e-04),
    3: (4.235883, -1.1207e-01, 5.5411e-02, 2.4393e-02, -3.602e-02, -2.99e-02),
    5: (-3.07936, -2.4704e-01, -5.95e-03, 3.50232e-01, -3.1983e-01, 9.05e-02),
    6: (-10.1558, 2.08573e-01, -2.1939e-01, 1.25986e-01, -3.776e-02, 4.38e-03),
    7: (2.661032, 2.7001e-02, -2.896e-02, 9.531e-03, -1.55e-03, 8.07e-05),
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
