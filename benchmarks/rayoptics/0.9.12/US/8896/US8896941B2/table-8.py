"""US8896941B2/table-8: camera lens, 5 elements, 23.65 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 23.65 / 2.88
HALF_FIELD = 31.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.6173, 1.49, (1.6779, 54.89)),  # 1
    (8.312, 1.08, None),
    (11.6554, 3.07, (1.883, 40.76)),
    (38.7445, 1.16, None),
    (0.0, 2.32, None),  # 5
    (0.0, 3.0702, None),  # 6: stop
    (0.0, 1.66, None),
    (-8.4037, 1.49, (1.8081, 22.76)),
    (-24.2702, 4.48, (1.755, 52.32)),
    (-10.6126, 0.33, None),  # 10
    (39.031, 4.48, (1.58913, 61.16)),
    (-35.5806, 16.8854, None),
    (0.0, 1.66, (1.51633, 64.14)),
    (0.0, 2.49, None),
    (0.0, 3.1, (1.51633, 64.14)),  # 15
    (0.0, 0.66, None),
    (0.0, 1.16, (1.51633, 64.14)),
    (0.0, 0.84, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8723, 1.0621e-04, 4.4647e-07, 3.3097e-09, 2.8274e-11),
    12: (-6.6807, 1.464e-05, -5.4585e-09, 6.7083e-10, -3.8102e-12),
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
