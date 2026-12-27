"""US11835689B2/embodiment-1: miniature camera lens, 6 elements, 5.952 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.952 / 1.9
HALF_FIELD = 41.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.633, None),  # 1: stop
    (2.246, 0.87, (1.5444, 55.82)),
    (11.46, 0.066, None),
    (7.749, 0.3, (1.67, 19.39)),
    (3.901, 0.467, None),  # 5
    (32.016, 0.302, (1.661, 20.53)),
    (23.936, 0.462, None),
    (-22.624, 0.686, (1.5444, 55.82)),
    (-70.404, 0.467, None),
    (3.624, 0.648, (1.5346, 55.69)),  # 10
    (102.359, 0.904, None),
    (9.133, 0.688, (1.5346, 55.69)),
    (1.993, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.412, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1297, 5.1026e-03, -1.2528e-02, 3.7348e-02, -5.3561e-02, 4.3674e-02, -2.0618e-02, 5.3837e-03, -6.602e-04, 2.0307e-05),
    3: (34.503, -1.0431e-02, 6.0865e-03, 1.1337e-02, -2.7515e-02, 3.1395e-02, -2.1876e-02, 9.2591e-03, -2.1793e-03, 2.1585e-04),
    4: (11.096, -1.4738e-02, -6.678e-04, 6.7782e-02, -1.4411e-01, 1.7182e-01, -1.2604e-01, 5.6203e-02, -1.395e-02, 1.4749e-03),
    5: (5.3184, -1.2645e-02, -1.7699e-02, 1.1355e-01, -2.6665e-01, 3.7163e-01, -3.209e-01, 1.6842e-01, -4.9197e-02, 6.1473e-03),
    6: (-128.21, -4.5268e-02, 3.8098e-02, -9.5143e-02, 1.2173e-01, -6.0289e-02, -2.9136e-02, 5.3798e-02, -2.5978e-02, 4.399e-03),
    7: (156.16, -4.4233e-02, 4.9967e-02, -1.231e-01, 1.9688e-01, -1.9583e-01, 1.2307e-01, -4.6793e-02, 9.7676e-03, -8.5628e-04),
    8: (-190.48, -4.3803e-02, 1.2207e-02, -1.8602e-02, 2.7891e-02, -2.6619e-02, 1.4952e-02, -4.6308e-03, 7.3215e-04, -4.6277e-05),
    9: (67.286, -7.1029e-02, 1.5559e-02, -7.0534e-04, -6.0925e-03, 5.9158e-03, -2.9671e-03, 8.5448e-04, -1.2886e-04, 7.7736e-06),
    10: (0.38034, -3.697e-02, 1.0837e-03, 3.6694e-03, -2.8472e-03, 9.629e-04, -1.9775e-04, 2.5656e-05, -1.8816e-06, 5.8097e-08),
    11: (-96.406, -8.7424e-03, 2.7747e-04, 2.2933e-03, -1.4061e-03, 3.4776e-04, -4.5099e-05, 3.2567e-06, -1.2451e-07, 1.9703e-09),
    12: (-155.78, -1.2061e-01, 3.5661e-02, -6.1285e-03, 7.6743e-04, -7.2022e-05, 4.8244e-06, -2.1295e-07, 5.4751e-09, -6.1653e-11),
    13: (-8.5424, -4.8499e-02, 1.3023e-02, -2.4449e-03, 3.1549e-04, -2.7517e-05, 1.5644e-06, -5.4447e-08, 1.0334e-09, -8.0131e-12),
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
