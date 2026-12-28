"""US11822051B2/table-16: camera lens, 7 elements, 14 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 14 / 3
HALF_FIELD = 16.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 3.2, (1.6349, 23.9)),  # 1
    (0.0, 3.2, (1.6349, 23.9)),
    (0.0, 2.0, None),
    (13.71404, 2.0018, (1.6714, 19.2)),
    (55.32403, 1.4, None),  # 5
    (35.29727, 0.8482, (1.5676, 37.3)),
    (4.46211, 0.0, None),
    (0.0, 4.97162, None),  # 8: stop
    (5.18735, 2.0, (1.5441, 56)),
    (-16.66537, 0.54, None),  # 10
    (-78.38531, 0.7534, (1.615, 25.9)),
    (5.82323, 0.15, None),
    (6.03058, 1.2, (1.5441, 56)),
    (-37.05267, 4.33772, None),
    (-16.98455, 3.38, (1.6714, 19.2)),  # 15
    (-8.15277, 0.6, None),
    (-12.93065, 1.2, (1.5441, 56)),
    (10.2727, 2.8, None),
    (0.0, 0.21, (1.5167, 64.1)),
    (0.0, 0.6673, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-17.06759429, 1.749133e-03, -4.16e-05, -1.88e-05, 7.64e-06, -1.59e-06, 2e-07, -1.51e-08, 6.3e-10, -1.12e-11),
    5: (-99.0, 2.102427e-03, -1.3639e-04, -6.2e-05, 3.86e-05, -1.16e-05, 2.05e-06, -2.16e-07, 1.26e-08, -3.09e-10),
    6: (0.0, -7.094306e-03, 2.0469e-04, 1.18376e-04, -4.09e-05, 6.77e-06, -4.99e-07, -1.19e-08, 4.6e-09, -2.2e-10),
    7: (0.0, -1.1132577e-02, 5.80983e-04, 1.76771e-04, -1.07038e-04, 3.17e-05, -5.9e-06, 6.87e-07, -4.52e-08, 1.29e-09),
    9: (0.0, -5.15609e-04, 1.54326e-04, -4.05e-05, 9.24e-06, -2.14e-06, 4.18e-07, -4.71e-08, 2.63e-09, -5.76e-11),
    10: (0.0, -2.883654e-03, 3.538801e-03, -1.5407e-03, 3.74512e-04, -5.61e-05, 5.63e-06, -3.96e-07, 1.8e-08, -3.8e-10),
    11: (0.0, -1.4051223e-02, 1.4146786e-02, -7.452772e-03, 2.291448e-03, -4.41117e-04, 5.54e-05, -4.54e-06, 2.25e-07, -5.1e-09),
    12: (0.0, -3.0444185e-02, 3.4796062e-02, -1.9961358e-02, 6.456359e-03, -1.255028e-03, 1.51868e-04, -1.15e-05, 5.11e-07, -1.05e-08),
    13: (0.0, -1.8370212e-02, 2.5606798e-02, -1.4720613e-02, 4.706285e-03, -8.97686e-04, 1.0534e-04, -7.53e-06, 3.06e-07, -5.56e-09),
    14: (0.0, 3.690253e-03, 1.061234e-03, -8.25921e-04, 4.18605e-04, -1.45434e-04, 3.31e-05, -4.61e-06, 3.53e-07, -1.14e-08),
    15: (0.0, 1.681159e-03, -2.14028e-04, 8.68e-05, -4.51e-05, 1.1e-05, -1.82e-06, 2.12e-07, -1.61e-08, 5.51e-10),
    16: (0.0, -4.431238e-03, 2.100181e-03, -5.15763e-04, 1.29339e-04, -3.15e-05, 5.01e-06, -4.54e-07, 2.14e-08, -4.11e-10),
    17: (0.0, -2.3148254e-02, 5.837524e-03, -7.75469e-04, 5.98e-05, -9.72e-06, 2.16e-06, -2.27e-07, 1.04e-08, -1.66e-10),
    18: (0.0, -1.6748439e-02, 4.220616e-03, -9.62916e-04, 2.20559e-04, -4.54e-05, 6.87e-06, -6.62e-07, 3.59e-08, -8.35e-10),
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
# From surface 18, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[17:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
