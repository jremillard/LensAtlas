"""US10642000B2/example-2: wide-angle lens, 6 elements, 2.31 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.31 / 2.24
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.5609, 0.436, (1.5439, 55.95)),  # 1
    (5.06221, 0.367, None),
    (-7.88884, 0.38, (1.5439, 55.95)),
    (-3.90747, -0.01, None),
    (0.0, 0.079, None),  # 5: stop
    (-33.73262, 0.508, (1.5439, 55.95)),
    (-3.0487, 0.076, None),
    (3.08079, 0.268, (1.6448, 22.44)),
    (2.43726, 0.116, None),
    (-11.36811, 1.32, (1.5352, 56.12)),  # 10
    (-0.79014, 0.066, None),
    (2.49374, 0.55, (1.615, 25.92)),
    (0.71293, 0.69, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.442, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (194.99, 1.171e-01, -3.072e-02, -1.7451e-03, 1.3702e-02, -1.4561e-02, 6.7712e-03, -1.4756e-03),
    2: (20.688, 1.738e-01, 7.2233e-02, -3.5467e-01, 5.0427e-01, -4.6732e-01, 1.0324e-01, 4.2441e-02),
    3: (13.135, 4.4499e-03, -6.8791e-02, 1.7519e-02, 7.2647e-02, 7.9966e-02, 7.6599e-02, -2.0719e-01),
    4: (-31.438, -1.3182e-02, 3.6309e-02, -2.3359e-01, -2.86e-01, 3.9538e+00, 1.6414e+01, -4.8301e+01),
    6: (0.0, -1.8912e-02, -2.568e-01, 6.7039e-02, 2.9072e-01, -2.6442e-01, -5.1332e-01, 5.5923e+00),
    7: (6.5918, -6.0388e-01, 1.2558e+00, -2.6341e+00, 2.9708e+00, -1.4929e+00, -3.8415e-03, 2.9478e-01),
    8: (5.07, -7.056e-01, 1.0085e+00, -1.816e+00, 2.1248e+00, -1.0799e+00, 1.8865e-01, -7.6606e-02),
    9: (-13.155, -5.3367e-02, -1.6006e-01, 4.2942e-01, -5.3717e-01, 3.1689e-01, -6.8439e-02, -2.9578e-03),
    10: (39.694, 1.3801e-01, -1.9539e-01, 3.1465e-01, -3.623e-01, 2.0634e-01, -4.3831e-02, 3.2581e-04),
    11: (-1.9244, 8.0159e-02, -2.8168e-01, 3.1808e-01, -2.1615e-01, 8.4997e-02, -1.3625e-02, 3.1478e-04),
    12: (-46.34, -2.9422e-02, -1.8708e-01, 1.9923e-01, -1.1269e-01, 3.3557e-02, -4.9184e-03, 3.274e-04),
    13: (-4.2297, -1.0729e-01, 3.975e-02, -6.9389e-03, -1.1954e-03, 7.6501e-04, -1.3206e-04, 8.1509e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
