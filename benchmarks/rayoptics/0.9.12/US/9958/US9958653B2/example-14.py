"""US9958653B2/example-14: camera lens, 12 elements, 14.43 mm, f/1.29. RayOptics 0.9.12.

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
EPD = 14.43 / 1.29
HALF_FIELD = 41.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (94.461, 1.5, (1.48749, 70.23)),  # 1
    (17.06, 4.0, None),
    (24.648, 1.5, (1.497, 81.61)),
    (15.578, 2.77, None),
    (28.855, 5.84, (2.001, 29.14)),  # 5
    (-68.444, 1.01, (1.51633, 64.14)),
    (14.314, 8.87, None),
    (-19.049, 1.2, (1.85478, 24.8)),
    (21.984, 6.04, (1.72916, 54.68)),
    (-30.416, 1.4, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (90.026, 5.97, (2.001, 29.14)),
    (-30.555, 0.4, None),
    (28.214, 8.26, (1.497, 81.61)),
    (-24.399, 1.2, (2.001, 29.14)),  # 15
    (-96.064, 2.1, None),
    (80.276, 1.2, (1.88202, 37.22)),
    (25.036, 7.85, None),
    (31.198, 7.41, (1.59201, 67.02)),
    (-19.644, 2.1, None),  # 20
    (-73.364, 1.5, (1.85478, 24.8)),
    (-233.212, 11.19, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.89045e-05, -2.89706e-07, 5.7579e-10),
    4: (0.0, 1.02371e-05, -3.76732e-07, 2.44918e-10),
    17: (0.0, 2.64635e-05, -3.91852e-08, 9.64945e-11),
    18: (0.0, 3.16821e-05, -1.05829e-08, 7.52656e-12),
    19: (0.0, -8.36939e-06, 2.75938e-08, -2.50887e-11),
    20: (0.0, 4.45445e-05, -4.44198e-08, 2.03637e-10),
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
