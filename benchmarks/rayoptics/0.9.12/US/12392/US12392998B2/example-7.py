"""US12392998B2/example-7: wide-angle lens, 4 elements, 0.188 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 0.188 / 2.8
HALF_FIELD = 59.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, (1.5168, 64.2)),  # 1
    (0.0, 0.041, (1.5229, 50.3)),
    (0.2465, 0.05, (1.63, 24)),
    (0.1028, 0.08, None),
    (0.1425, 0.064, (1.59, 31)),  # 5
    (0.0, 0.102, (1.5168, 64.2)),
    (0.0, 0.102, (1.5168, 64.2)),  # 7: stop
    (0.0, 0.07, (1.5229, 50.3)),
    (-0.1428, 0.009, None),
    (0.0, 0.1, (1.5168, 64.2)),  # 10
    (0.0, 0.254, (1.5168, 64.2)),
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.0461324, 3.75925e+02, -1.37514e+04, 5.67395e+05, -3.42776e+07, 5.79769e+08),
    4: (-2.18853, 2.16476e+02, -1.68891e+04, 3.8122e+05, 8.71747e+05, -1.48286e+08),
    5: (-9.4232, 2.98735e+02, -4.17697e+04, 3.28692e+06, -1.67034e+08, 3.76355e+09),
    9: (0.0835618, 1.00261e+02, -5.63149e+03, 1.08499e+06, -6.72626e+07, 1.96066e+09),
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
