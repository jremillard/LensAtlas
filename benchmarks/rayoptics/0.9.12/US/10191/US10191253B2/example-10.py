"""US10191253B2/example-10: camera lens, 12 elements, 20.62 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 20.62 / 1.29
HALF_FIELD = 31.165

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.139, 1.5, (1.48749, 70.23)),  # 1
    (19.428, 2.14, None),
    (25.204, 3.0, (2.001, 29.14)),
    (30.0, 0.89, None),
    (32.668, 3.89, (2.001, 29.14)),  # 5
    (145.374, 1.06, (1.69895, 30.13)),
    (15.005, 7.16, None),
    (-16.973, 1.2, (1.85478, 24.8)),
    (33.157, 6.55, (1.8044, 39.59)),
    (-31.101, 0.4, None),  # 10
    (-291.093, 4.14, (2.001, 29.14)),
    (-33.778, 0.55, None),
    (31.502, 4.59, (1.72916, 54.68)),
    (-2185.944, 1.4, None),
    (0.0, 4.14, None),  # 15: stop
    (228.186, 1.2, (1.58313, 59.38)),
    (18.79, 9.36, None),
    (30.585, 7.76, (1.6935, 53.21)),
    (-27.119, 2.2, None),
    (-47.315, 1.5, (1.85478, 24.8)),  # 20
    (25.46, 5.95, (1.72916, 54.68)),
    (-38.878, 13.73, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -3.19803e-05, 2.26858e-07, -5.60129e-10),
    17: (0.0, -3.67839e-05, 2.04164e-07, -5.35483e-10),
    18: (0.0, -5.17599e-06, -6.11069e-09, -2.12624e-11),
    19: (0.0, 1.87622e-05, -1.76699e-08, -1.41729e-12),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
