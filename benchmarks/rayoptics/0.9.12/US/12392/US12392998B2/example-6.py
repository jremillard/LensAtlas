"""US12392998B2/example-6: wide-angle lens, 4 elements, 0.22 mm, f/2.79. RayOptics 0.9.12.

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
EPD = 0.22 / 2.79
HALF_FIELD = 59.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, (1.5168, 64.2)),  # 1
    (0.0, 0.025, (1.5229, 50.3)),
    (0.0953, 0.116, None),
    (0.1641, 0.089, (1.59, 31)),
    (0.0, 0.102, (1.5168, 64.2)),  # 5
    (0.0, 0.102, (1.5168, 64.2)),
    (0.0, 0.03, (1.633, 23.3)),  # 7: stop
    (0.0901, 0.11, (1.69, 35)),
    (-0.3208, 0.048, None),
    (0.0, 0.1, (1.5168, 64.2)),  # 10
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.5123, 1.50191e+02, -5.41471e+03, 8.59473e+04, 2.08109e+06, -6.15035e+07),
    4: (-2.57106, 3.13721e+01, 5.22013e+02, -1.34901e+05, 7.80377e+06, -1.52685e+08),
    8: (-0.318691, -1.97315e+02, -1.82279e+03, -1.67855e+06, 2.82214e+08, -2.05717e+10),
    9: (5.11486, 5.54827e+01, -2.90091e+03, 5.31654e+05, -3.70522e+07, 1.24796e+09),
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
