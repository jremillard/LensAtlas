"""US8503096B2/example-1: camera lens, 7 elements, 25.669 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 25.669 / 1.44
HALF_FIELD = 22.9335

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.7454, 4.2023, (1.883, 40.8)),  # 1
    (68.346, 0.5883, None),
    (39.4209, 1.2, (1.51198, 54.6)),
    (10.0271, 5.9782, None),
    (0.0, 5.64, None),  # 5: stop
    (-11.0338, 1.0, (1.80518, 25.5)),
    (34.6783, 6.5496, (1.883, 40.8)),
    (-17.8413, 0.1, None),
    (37.3883, 4.2055, (1.80139, 45.4)),
    (-32.9163, 1.91, None),  # 10
    (-126.8308, 1.0, (1.68893, 31.2)),
    (27.174, 6.2273, None),
    (114.1915, 3.9262, (1.8348, 42.7)),
    (-33.7912, 18.033163, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 2.11487e-05, -4.74672e-08, 2.19448e-10, -5.03837e-13, 0.0),
    11: (0.0, 3.62979e-05, -4.48579e-07, 2.76766e-09, -7.32635e-12, 2.28019e-15),
    12: (0.0, 4.2924e-05, -4.05961e-07, 2.90164e-09, -1.27839e-11, 3.16035e-14),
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
