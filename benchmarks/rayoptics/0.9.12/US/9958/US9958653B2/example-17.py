"""US9958653B2/example-17: camera lens, 13 elements, 14.43 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 14.43 / 1.28
HALF_FIELD = 40.19

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (56.666, 1.5, (1.48749, 70.23)),  # 1
    (17.381, 4.0, None),
    (26.13, 1.5, (1.497, 81.61)),
    (14.593, 5.45, None),
    (36.407, 5.7, (2.001, 29.14)),  # 5
    (-43.0, 1.07, (1.51633, 64.14)),
    (17.284, 6.73, None),
    (-16.026, 1.2, (1.85478, 24.8)),
    (31.874, 5.8, (1.72916, 54.68)),
    (-24.566, 1.4, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (74.674, 5.36, (2.001, 29.14)),
    (-35.918, 0.4, None),
    (38.381, 7.78, (1.497, 81.61)),
    (-21.723, 1.2, (2.001, 29.14)),  # 15
    (-51.835, 2.1, None),
    (-876.835, 1.9, (1.497, 81.61)),
    (4834.356, 1.01, (1.88202, 37.22)),
    (34.099, 6.79, None),
    (26.746, 7.9, (1.59201, 67.02)),  # 20
    (-19.467, 2.1, None),
    (-101.033, 1.5, (1.85478, 24.8)),
    (665.463, 11.44, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 3.02491e-05, -2.96892e-07, 7.24372e-10),
    4: (0.0, 2.08903e-05, -3.62573e-07, -1.14396e-10),
    17: (0.0, 4.34401e-05, -7.16017e-08, 2.37592e-10),
    19: (0.0, 2.76916e-05, -1.05004e-08, 3.38439e-11),
    20: (0.0, -1.95186e-05, 2.00819e-08, -8.54673e-12),
    21: (0.0, 4.36333e-05, -5.29835e-08, 2.2944e-10),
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
