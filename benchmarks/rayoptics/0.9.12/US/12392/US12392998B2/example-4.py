"""US12392998B2/example-4: wide-angle lens, 4 elements, 0.224 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.224 / 2.83
HALF_FIELD = 59.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, (1.5168, 64.2)),  # 1
    (0.0, 0.045, (1.5229, 50.3)),
    (1.111, 0.035, (1.63, 24)),
    (0.1177, 0.13, None),
    (0.1338, 0.119, (1.5229, 50.3)),  # 5
    (0.0, 0.1, (1.5168, 64.2)),
    (0.0, 0.053, None),  # 7: stop
    (0.2364, 0.068, (1.5229, 50.3)),
    (0.0, 0.1, (1.5168, 64.2)),
    (0.0, 0.3, (1.5168, 64.2)),  # 10
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (43.4938, -3.46661e+01, 9.70226e+04, -1.33543e+07, 8.47604e+08, -2.5218e+10, 2.77359e+11),
    4: (-19.1555, 6.74896e+02, -8.57074e+04, 7.38633e+06, -3.82658e+08, 1.0865e+10, -1.33472e+11),
    5: (-7.656, 3.32416e+02, -4.71671e+04, 6.29776e+06, -5.92395e+08, 3.21338e+10, -7.47792e+11),
    8: (-75.4882, 2.56483e+02, -5.59008e+04, 7.1829e+06, -5.22184e+08, 1.97653e+10, -3.01523e+11),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
