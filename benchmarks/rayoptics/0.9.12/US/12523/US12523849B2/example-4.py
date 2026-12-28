"""US12523849B2/example-4: miniature camera lens, 5 elements, 4.36 mm, f/2.47. RayOptics 0.9.12.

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
EPD = 4.36 / 2.47
HALF_FIELD = 33.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.26, None),  # 1: stop
    (1.6467, 0.6002, (1.55, 56.1)),
    (-20.029, 0.1069, None),
    (-4.8061, 0.2959, (1.67, 20.4)),
    (-30.0, 0.4202, None),  # 5
    (15.9716, 0.3072, (1.67, 20.4)),
    (6.3211, 0.1521, None),
    (-6.8701, 1.694, (1.55, 56.1)),
    (-2.2369, 0.4609, None),
    (7.2189, 0.6161, (1.54, 55.8)),  # 10
    (1.4028, 0.7801, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.5657, 1.0907e-02, -2.2412e-04, -1.6837e-04, -3.6577e-05, -5.0834e-06, -5.0391e-07, 3.7614e-09, 4.2097e-08, -1.0675e-08),
    3: (-90.0, -3.6535e-03, -3.226e-04, -3.2132e-04, -1.6471e-05, -1.2138e-04, -8.1696e-05, -3.2769e-05, -7.1535e-06, 7.7555e-08),
    4: (-24.756, 3.7921e-03, 2.5726e-03, -1.3414e-04, 1.1389e-04, -1.0646e-04, -6.4163e-05, -3.0029e-05, -9.2995e-06, -1.66e-06),
    5: (90.0, -7.2603e-03, 3.1495e-04, -3.8203e-04, 5.0565e-05, -2.1726e-05, -4.7425e-06, -2.7897e-06, -4.8042e-07, -6.5213e-07),
    6: (90.0, -1.301e-01, 2.3882e-03, -6.3214e-04, -5.3113e-05, -6.1863e-05, -1.9156e-05, -1.3484e-05, -3.6461e-06, -1.6678e-06),
    7: (-4.2959, -1.0634e-01, 1.8342e-02, 9.9273e-04, 3.3995e-04, 2.9382e-05, 9.3539e-06, -1.3419e-05, -5.6644e-06, -1.952e-06),
    8: (-90.0, -7.0677e-02, 1.132e-02, 9.9246e-04, 6.5629e-04, 1.9069e-04, -3.7528e-06, -6.3136e-05, -3.2552e-05, -9.8428e-06),
    9: (-6.8222, -9.1719e-03, 3.7445e-02, -1.3878e-02, 1.6731e-03, -5.8103e-04, 2.5193e-04, -6.9311e-05, 6.1701e-06, 5.6877e-07),
    10: (-9.3307, -8.1295e-01, 2.6531e-01, -1.0474e-01, 2.4538e-02, -1.1802e-02, 3.6528e-03, -1.8184e-03, 5.645e-04, -1.6619e-04),
    11: (-4.7569, -8.8334e-01, 1.5869e-01, -7.1378e-02, 2.2588e-02, -1.1191e-02, 4.3254e-03, -2.0077e-03, 7.1033e-04, -3.0007e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
