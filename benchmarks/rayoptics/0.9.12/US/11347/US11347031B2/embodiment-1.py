"""US11347031B2/embodiment-1: miniature camera lens, 6 elements, 4.623 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.623 / 2.4
HALF_FIELD = 34.455

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.749, None),  # 1: stop
    (-15.227, 0.31, (1.5439, 55.95)),
    (-5.143, 0.202, None),
    (1.964, 0.423, (1.5352, 56.12)),
    (2.472, 0.313, None),  # 5
    (9.766, 0.477, (1.5439, 55.95)),
    (-3.529, 0.166, None),
    (-1.336, 0.434, (1.6713, 19.24)),
    (-6.372, 0.063, None),
    (5.418, 0.3, (1.615, 25.92)),  # 10
    (-3.054, 2.004, None),
    (-4.02, 0.3, (1.5439, 55.95)),
    (8.418, 0.047, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.69, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.0474, 8.8532e-02, 9.1938e-03, -1.1395e-02, 2.6568e-02, -2.6829e-02, 1.4094e-02, -2.7607e-03, 0.0, 0.0),
    3: (0.0, 1.6951e-01, -4.3903e-02, 5.3448e-02, 3.7493e-03, -4.7189e-02, 4.4138e-02, -1.1097e-02, 0.0, 0.0),
    4: (0.0, 1.5153e-02, -1.806e-02, 1.923e-02, -4.3094e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.607e-01, 6.9405e-02, -7.0698e-02, 4.4014e-02, -5.503e-03, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.227e-01, -7.6782e-02, 1.0444e-01, -2.1527e-01, 2.4903e-01, -1.0086e-01, 0.0, 0.0, 0.0),
    7: (0.0, -9.2973e-02, -1.7251e-01, 2.8522e-01, -2.4897e-01, 1.2485e-01, -3.1807e-02, 0.0, 0.0, 0.0),
    8: (0.0, 1.3511e-01, -2.4442e-01, 5.2731e-01, -5.1049e-01, 1.7455e-01, 2.1752e-02, -1.4103e-02, 0.0, 0.0),
    9: (0.0, -1.2133e-01, -1.5217e-01, 4.8546e-01, -5.0759e-01, 2.1134e-01, -1.5932e-02, -5.8127e-03, 0.0, 0.0),
    10: (0.0, -1.9193e-01, 3.7883e-02, -3.3894e-01, 8.815e-01, -9.1664e-01, 4.453e-01, -8.3322e-02, 0.0, 0.0),
    11: (0.0, 5.5037e-02, 2.855e-02, -3.6603e-01, 6.7199e-01, -5.2295e-01, 1.9682e-01, -2.9479e-02, 0.0, 0.0),
    12: (0.0, -3.2811e-02, -4.755e-02, 6.3089e-02, -4.272e-02, 1.9111e-02, -5.592e-03, 1.0065e-03, -9.9725e-05, 4.1353e-06),
    13: (0.0, -2.3631e-02, -4.6156e-02, 4.498e-02, -2.3687e-02, 7.8975e-03, -1.6908e-03, 2.2484e-04, -1.6957e-05, 5.5732e-07),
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
