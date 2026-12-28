"""US8982482B2/example-4: camera lens, 6 elements, 17.48 mm, f/2.89. RayOptics 0.9.12.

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
EPD = 17.48 / 2.89
HALF_FIELD = 35.115

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.521, 1.16, (1.48749, 70.23)),  # 1
    (9.478, 2.57, None),
    (18.234, 2.28, (1.834, 37.16)),
    (-19.996, 0.69, (1.56732, 42.82)),
    (50.747, 1.84, None),  # 5
    (0.0, 4.17, None),  # 6: stop
    (-9.562, 0.45, (1.75211, 25.05)),
    (62.35, 5.81, (1.72916, 54.68)),
    (-10.71, 0.31, None),
    (26.835, 3.2, (1.6935, 53.21)),  # 10
    (-103.176, 17.15, None),
    (0.0, 4.05, (1.51633, 64.14)),
    (0.0, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (1.426, 1.6848e-05, 1.47553e-07, 4.73417e-09),
    11: (-21.829, 6.47465e-05, 2.8097e-09, 8.17464e-09),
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
