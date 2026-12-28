"""US10598895B2/embodiment-2: miniature camera lens, 7 elements, 3.774 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.774 / 2.2
HALF_FIELD = 38.455

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.04, None),  # 1: stop
    (25.4797, 0.2, (1.6713, 19.24)),
    (12.6588, 0.114, None),
    (2.5325, 0.579, (1.5445, 55.99)),
    (-7.0478, 0.03, None),  # 5
    (4.488, 0.2, (1.6713, 19.24)),
    (3.071, 0.55, None),
    (13.6529, 0.438, (1.7174, 29.5)),
    (3.8479, 0.17, None),
    (-13.1769, 1.06, (1.5388, 56.07)),  # 10
    (-0.821, 0.02, None),
    (20.4661, 0.2, (1.755, 51.16)),
    (3.4055, 0.403, None),
    (1.5679, 0.2, (1.5388, 56.07)),
    (0.6535, 0.571, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-97.562, -4.6727e-02, 7.2961e-02, -4.7826e-02, 1.9075e-02, -5.5809e-02, 9.7645e-02, -5.3245e-02),
    3: (-26.538, -8.4771e-02, 1.3302e-01, 2.9129e-02, -2.331e-01, 1.1148e-01, 1.6564e-01, -1.4396e-01),
    4: (-14.532, 2.5472e-02, 2.66e-03, 1.2175e-02, -7.7262e-02, -7.9172e-02, 2.2511e-01, -1.5543e-01),
    5: (-14.264, -6.8277e-02, -6.4552e-02, 1.2793e-01, -1.6203e-01, 6.5072e-03, 9.5402e-02, -5.3402e-02),
    6: (0.0, -6.3058e-02, -7.2265e-02, 9.6131e-02, -7.5697e-02, -3.4853e-02, 8.4927e-02, -2.4345e-02),
    7: (0.0, -6.4178e-02, -5.4449e-02, 4.3955e-02, -2.9753e-02, -2.6662e-02, 4.2013e-02, -9.8493e-03),
    8: (-96.29, -1.2849e-01, -5.1797e-03, -1.8306e-02, 2.7942e-02, 1.3772e-02, -3.3375e-02, 1.3375e-02),
    9: (5.5719, -1.0024e-01, 3.7061e-03, 3.2413e-03, 6.1087e-04, 1.7794e-03, -1.0847e-03, 4.5264e-05),
    10: (42.672, 6.341e-04, 2.1655e-02, -8.9917e-03, 6.322e-05, 1.0619e-03, 5.8293e-05, -1.5927e-04),
    11: (-3.1777, -7.625e-02, 3.2704e-02, -4.6694e-04, -4.123e-04, -1.0812e-04, -3.6253e-05, 1.643e-06),
    12: (88.11, -1.4893e-02, -1.8223e-03, -4.058e-04, -2.6095e-04, 2.1707e-05, 1.0417e-05, 1.0697e-06),
    13: (-30.272, -1.6976e-02, -1.7303e-03, -1.7814e-04, 1.5185e-05, 5.4702e-06, 9.4801e-07, 1.7934e-07),
    14: (-28.785, -4.3717e-02, 1.8275e-03, 3.6376e-04, 1.5874e-05, -1.6084e-06, -4.22e-07, -9.1929e-08),
    15: (-5.1295, -3.7457e-02, 5.4377e-03, -4.0907e-04, -8.0313e-06, 7.6617e-07, 2.5206e-07, -1.9605e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
