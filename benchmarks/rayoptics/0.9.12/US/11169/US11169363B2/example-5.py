"""US11169363B2/example-5: miniature camera lens, 7 elements, 4.21 mm, f/2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.21 / 2.13
HALF_FIELD = 39.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.8601, 0.24, (1.544, 55.57)),  # 1
    (9.8706, 0.19, None),
    (0.0, -0.15, None),  # 3: stop
    (4.2527, 0.5253, (1.544, 55.57)),
    (-8.0121, 0.033, None),  # 5
    (4.4226, 0.24, (1.671, 19.24)),
    (2.2934, 0.5798, None),
    (5.9367, 0.24, (1.635, 23.97)),
    (5.0517, 0.2821, None),
    (-2.7123, 0.4528, (1.544, 55.57)),  # 10
    (-1.5814, 0.03, None),
    (110.7996, 0.4422, (1.65, 21.54)),
    (-386.2523, 0.3341, None),
    (3.2983, 0.4882, (1.544, 55.57)),
    (1.2815, 0.5, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.119618, -7.58426e-02, -6.039722e-02, 7.129003e-02, -4.673708e-02, 2.077377e-02, -3.946518e-03, 0.0),
    2: (0.0, 4.212414e-02, -1.144875e-01, 6.549679e-02, -3.958054e-02, 2.666707e-02, -7.073556e-03, 0.0),
    4: (13.2388, 1.661576e-01, -8.533486e-02, 3.09331e-02, -2.883378e-02, 9.995412e-03, 0.0, 0.0),
    5: (0.0, -2.941222e-02, 1.400833e-01, -1.463996e-01, 6.242907e-02, -3.192561e-02, 2.640954e-02, 0.0),
    6: (0.0, -8.855759e-02, 2.090077e-01, -2.067023e-01, 5.009526e-02, 2.23609e-02, 6.741982e-04, 0.0),
    7: (-5.770253, 1.602557e-02, 6.848954e-02, 2.667041e-02, -8.505825e-02, 3.610562e-02, 1.76361e-02, 0.0),
    8: (0.0, -1.6656e-01, 1.561221e-01, -2.557359e-01, 2.214793e-01, -8.311034e-02, 4.501481e-03, 2.945119e-03),
    9: (0.0, -1.595458e-01, 9.965457e-02, -7.869376e-02, -1.05878e-02, 4.657178e-02, -2.20051e-02, 3.540119e-03),
    10: (-2.669948, -1.142745e-01, 1.388004e-01, -1.182545e-01, 5.291877e-02, -7.601432e-03, 0.0, 0.0),
    11: (-1.376121, -9.623048e-02, 1.748223e-01, -2.981512e-01, 3.010704e-01, -1.554546e-01, 4.003229e-02, -4.096957e-03),
    12: (0.0, 7.144468e-02, -1.250066e-01, 7.822683e-02, -2.693368e-02, 3.510244e-03, 7.511942e-05, -3.028343e-05),
    13: (0.0, 6.20317e-02, -1.047211e-01, 6.673987e-02, -2.4777e-02, 5.050589e-03, -5.134509e-04, 1.995363e-05),
    14: (-0.07901102, -2.950687e-01, 1.208786e-01, -3.649851e-02, 8.8401e-03, -1.405462e-03, 1.207896e-04, -4.18053e-06),
    15: (-4.970906, -1.393296e-01, 6.486657e-02, -2.114458e-02, 4.264996e-03, -4.984456e-04, 3.027275e-05, -7.261609e-07),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
