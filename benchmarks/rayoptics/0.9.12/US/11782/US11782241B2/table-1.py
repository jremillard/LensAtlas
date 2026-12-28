"""US11782241B2/table-1: miniature camera lens, 8 elements, 5.426 mm, f/1.483. RayOptics 0.9.12.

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
EPD = 5.426 / 1.483
HALF_FIELD = 41.372

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.908, 0.476, (1.546, 56.093)),  # 1
    (3.387, 0.03, None),
    (3.285, 0.694, (1.546, 56.093)),
    (-58.828, 0.063, None),
    (7.581, 0.231, (1.678, 19.236)),  # 5
    (3.915, 0.561, None),  # 6: stop
    (78.965, 0.551, (1.546, 56.093)),
    (-10.78, 0.136, None),
    (-5.597, 0.663, (1.678, 19.236)),
    (-16.529, 0.241, None),  # 10
    (4.132, 0.433, (1.546, 56.093)),
    (3.746, 0.209, None),
    (2.324, 0.513, (1.619, 25.96)),
    (7.566, 0.734, None),
    (21.462, 0.481, (1.546, 56.093)),  # 15
    (2.355, 0.203, None),
    (0.0, 0.21, (1.518, 64.197)),
    (0.0, 0.69, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.161359, -4.5e-03, -1.0639e-02, 1.13804e-02, -1.1834e-02, 6.2255e-03, -1.743e-03, 2.657e-04, -2.03e-05, 5.719e-07),
    2: (-17.79572, 2.71989e-02, -1.27359e-01, 1.276793e-01, -6.6419e-02, 1.92845e-02, -2.627e-03, -5.46e-05, 6.1e-05, -5.29e-06),
    3: (-0.394421, -6.839e-03, -8.5757e-02, 1.044285e-01, -5.8743e-02, 2.19575e-02, -6.309e-03, 1.3448e-03, -1.75e-04, 9.237e-06),
    4: (68.854827, 4.17806e-02, -5.9437e-02, 6.14116e-02, -4.698e-02, 2.49452e-02, -8.924e-03, 2.0787e-03, -2.88e-04, 1.783e-05),
    5: (13.616437, 1.713e-04, -4.6932e-02, 5.58236e-02, -4.5132e-02, 2.67364e-02, -1.0911e-02, 2.9404e-03, -4.74e-04, 3.44e-05),
    6: (3.5288088, -3.381e-02, 6.543e-04, 1.8061e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.9209e-02, 2.5497e-03, -2.5359e-02, 3.4472e-02, -2.8867e-02, 1.44453e-02, -3.997e-03, 5.266e-04, -2.08e-05),
    8: (27.786931, -1.2056e-02, -1.2508e-02, -1.2175e-02, 2.88898e-02, -3.4211e-02, 2.33163e-02, -8.771e-03, 1.6942e-03, -1.32e-04),
    9: (7.1228227, -1.4765e-02, 6.3038e-03, -4.7259e-02, 8.17477e-02, -7.9874e-02, 4.74187e-02, -1.6529e-02, 3.089e-03, -2.38e-04),
    10: (31.071146, -3.2553e-02, 1.51876e-02, -2.6017e-02, 2.35163e-02, -1.2324e-02, 4.065e-03, -8.39e-04, 9.91e-05, -5.06e-06),
    11: (-51.95889, 2.60382e-02, 9.4448e-03, -1.6928e-02, 9.7004e-03, -3.54e-03, 8.489e-04, -1.29e-04, 1.119e-05, -4.13e-07),
    12: (-37.5691, -5.6113e-02, 6.70501e-02, -3.4245e-02, 1.01176e-02, -1.932e-03, 2.385e-04, -1.82e-05, 7.707e-07, -1.39e-08),
    13: (-4.553114, 2.1547e-03, -3.592e-03, -5.109e-03, 2.7771e-03, -7.61e-04, 1.281e-04, -1.27e-05, 6.725e-07, -1.45e-08),
    14: (2.6306482, 8.54149e-02, -5.7605e-02, 1.74916e-02, -3.523e-03, 4.869e-04, -4.53e-05, 2.727e-06, -9.72e-08, 1.559e-09),
    15: (12.465682, -6.2426e-02, 9.0269e-03, 1.264e-04, -1.59e-04, 1.94e-05, -1.2e-06, 4.228e-08, -8.28e-10, 7.082e-12),
    16: (-0.893789, -9.9427e-02, 2.90479e-02, -7.321e-03, 1.3488e-03, -1.68e-04, 1.377e-05, -7.05e-07, 2.041e-08, -2.55e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
