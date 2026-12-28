"""US9348114B2/table-9: miniature camera lens, 6 elements, 5.453 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 5.453 / 1.8
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.58787, None),  # 1: stop
    (2.26771, 0.803238, (1.565, 58)),
    (81.26705, 0.147756, None),
    (98.33921, 0.23, (1.64, 23.3)),
    (3.96217, 0.238779, None),  # 5
    (2.0534, 0.23, (1.565, 58)),
    (1.92926, 0.893672, None),
    (6.4596, 0.569352, (1.573, 49.7)),
    (10.9472, 0.676192, None),
    (-14.5854, 0.687274, (1.565, 58)),  # 10
    (-1.6694, 0.597669, None),
    (-4.94874, 0.23, (1.556, 56.5)),
    (2.2021, 0.8, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.2, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.450521, 5.67247e-03, 5.78422e-04, 4.67738e-04, -5.00953e-05, 0.0, 0.0),
    3: (-48.725365, -1.13247e-03, 1.83538e-03, -2.92108e-04, -1.02588e-05, 0.0, 0.0),
    4: (49.761318, 2.41397e-02, -7.05648e-03, 2.02366e-03, -1.89609e-04, 0.0, 0.0),
    5: (5.002971, 8.94641e-03, 5.97922e-03, -4.95587e-03, 1.7443e-03, 0.0, 0.0),
    6: (-6.351272, -5.64763e-03, -6.34865e-03, -4.44705e-04, 1.1276e-03, 0.0, 0.0),
    7: (-4.129536, -1.16224e-02, 9.34168e-04, -1.54792e-03, 8.98805e-04, 0.0, 0.0),
    8: (-22.965676, -9.13135e-03, 4.23115e-04, 1.71396e-04, -5.56859e-05, 0.0, 0.0),
    9: (-42.090107, -1.75262e-02, -1.60304e-04, 4.58855e-05, 4.24351e-06, 0.0, 0.0),
    10: (26.470813, -1.42395e-02, 1.55908e-04, -2.77803e-04, 1.71584e-05, 4.37066e-06, 6.01448e-08),
    11: (-4.117222, -1.19845e-02, 1.958e-03, 1.77573e-05, -5.45936e-06, -8.4924e-07, -1.90929e-08),
    12: (-22.741768, -2.0441e-03, -2.84462e-05, 4.59809e-05, -2.53949e-06, -3.88178e-09, 2.0686e-09),
    13: (-12.238399, -8.90659e-03, 7.95321e-04, -9.11028e-05, 1.11817e-06, 1.90218e-07, -4.0944e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
