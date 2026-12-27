"""US8896941B2/table-7: camera lens, 5 elements, 23.65 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 23.65 / 2.92
HALF_FIELD = 31.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.2362, 2.16, (1.6779, 54.89)),  # 1
    (8.9464, 1.0, None),
    (12.5597, 3.23, (1.883, 40.76)),
    (47.0545, 0.41, None),
    (0.0, 2.9, None),  # 5
    (0.0, 3.38, None),  # 6: stop
    (0.0, 2.07, None),
    (-8.6712, 1.63, (1.8081, 22.76)),
    (-25.1262, 4.77, (1.755, 52.32)),
    (-11.1163, 0.33, None),  # 10
    (38.1602, 4.88, (1.59201, 67.02)),
    (-34.3949, 12.8065, None),
    (0.0, 0.83, (1.51633, 64.14)),
    (0.0, 7.63, None),
    (0.0, 3.1, (1.51633, 64.14)),  # 15
    (0.0, 0.5, None),
    (0.0, 1.16, (1.51633, 64.14)),
    (0.0, 0.89, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.7327, -2.0039e-04, -3.5129e-06, 2.5209e-08, -2.8849e-09),
    12: (-20.0, -3.1738e-05, 3.5586e-07, -1.6131e-09, 3.2862e-12),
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
