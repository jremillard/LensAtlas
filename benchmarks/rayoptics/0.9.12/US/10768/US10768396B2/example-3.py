"""US10768396B2/example-3: wide-angle lens, 14 elements, 7.14 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 7.14 / 2.88
HALF_FIELD = 57.355

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.534, 2.7, (1.883, 40.8)),  # 1
    (22.807, 4.64, None),
    (27.509, 2.5, (1.883, 40.8)),
    (18.423, 3.24, None),
    (22.194, 2.5, (1.8061, 40.88)),  # 5
    (12.308, 11.39, None),
    (-52.674, 1.7, (1.437, 95.1)),
    (28.15, 4.17, (1.8061, 33.27)),
    (176.442, 28.14, None),
    (15.571, 4.0, (1.8061, 40.88)),  # 10
    (20.314, 6.89, None),
    (0.0, 1.25, None),  # 12: stop
    (37.996, 0.75, (1.673, 38.15)),
    (25.377, 2.82, (1.497, 81.54)),
    (-21.144, 2.93, None),  # 15
    (-12.171, 0.8, (1.51633, 64.14)),
    (12.171, 3.09, (1.497, 81.54)),
    (-2449.791, 0.15, None),
    (22.985, 4.06, (1.437, 95.1)),
    (-17.837, 0.15, None),  # 20
    (42.216, 3.0, (1.497, 81.61)),
    (-22.203, 1.0, None),
    (-222.327, 0.8, (1.90366, 31.32)),
    (17.758, 1.66, None),
    (33.753, 3.81, (1.51633, 64.06)),  # 25
    (-38.501, 14.74, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 5.37803e-05, -3.98313e-07, 1.09495e-09, -1.05283e-12, 0.0),
    6: (-0.478, 4.93152e-05, -5.07624e-07, -1.02107e-09, 1.42456e-11, -3.67902e-14),
    10: (0.0, 4.49075e-05, 3.50017e-07, -1.81083e-10, 3.28059e-11, 0.0),
    11: (2.202, 6.05422e-05, 8.77251e-07, -9.79817e-09, 1.99367e-10, 0.0),
    21: (0.0, -5.69423e-05, 7.115e-08, -6.67964e-09, 1.999e-11, 0.0),
    22: (0.0, 2.96556e-05, 1.3588e-07, -6.35669e-09, 3.90872e-11, 0.0),
    25: (0.0, 1.36963e-05, -1.93487e-07, 3.03819e-10, 0.0, 0.0),
    26: (0.0, 4.17364e-05, -3.01793e-07, 1.61491e-09, -1.53276e-11, 5.82244e-14),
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
