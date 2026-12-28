"""US10330892B2/example-4: miniature camera lens, 8 elements, 9.62 mm, f/1.4. RayOptics 0.9.12.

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
EPD = 9.62 / 1.4
HALF_FIELD = 35.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.654, 1.44, (1.5443, 55.86)),  # 1
    (-52.527, 0.007, None),
    (0.0, 0.03, None),  # 3: stop
    (28.912, 0.842, (1.5348, 55.66)),
    (-118.994, 0.025, None),  # 5
    (5.861, 0.582, (1.6503, 21.54)),
    (3.611, 1.18, None),
    (-56.607, 1.153, (1.5348, 55.66)),
    (-20.09, 0.03, None),
    (29.194, 1.42, (1.5348, 55.66)),  # 10
    (20.931, 0.717, None),
    (-71.271, 1.06, (1.5443, 55.86)),
    (-4.273, 0.03, None),
    (39.334, 1.314, (1.6142, 25.58)),
    (12.785, 1.091, None),  # 15
    (-596.915, 0.976, (1.5348, 55.66)),
    (4.724, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.707, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.044e-04, -1.134e-04, 7.029e-06, -5.055e-07, 0.0, 0.0, 0.0),
    2: (0.0, 3.227e-05, 5.863e-05, -4.682e-06, -1.102e-07, 0.0, 0.0, 0.0),
    4: (0.0, 9.688e-04, 8.367e-06, 6.253e-06, -3.811e-07, 0.0, 0.0, 0.0),
    5: (0.0, 1.467e-04, -5.099e-06, -7.302e-06, 2.23e-07, 0.0, 0.0, 0.0),
    6: (0.0, -1.06e-02, 1.133e-03, -9.659e-05, 3.085e-06, 0.0, 0.0, 0.0),
    7: (0.0, -1.329e-02, 1.165e-03, -1.134e-04, 4.749e-06, -1.938e-07, 0.0, 0.0),
    8: (0.0, 7.142e-04, -4.235e-04, 2.352e-05, -1.274e-06, 0.0, 0.0, 0.0),
    9: (0.0, -1.174e-03, -2.137e-04, -7.893e-06, 1.974e-06, 0.0, 0.0, 0.0),
    10: (0.0, -5.103e-03, 4.127e-06, 1.013e-05, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -5.227e-03, -1.359e-04, 2.546e-06, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -2.272e-03, 2.129e-04, -3.919e-05, 1.324e-06, 0.0, 0.0, 0.0),
    13: (-2.212, 1.136e-03, 1.929e-04, -2.471e-05, 8.844e-07, 0.0, 0.0, 0.0),
    14: (0.0, 2.994e-04, -6.053e-05, -4.085e-05, 5.056e-06, -2.651e-07, 5.185e-09, 0.0),
    15: (0.0, 3.755e-04, -4.308e-04, 3.645e-05, -1.847e-06, 5.787e-08, -1.028e-09, 7.869e-12),
    16: (0.0, -6.789e-03, 1.284e-04, 1.574e-05, -8.775e-07, 1.751e-08, -1.262e-10, 0.0),
    17: (-6.517, -5.093e-03, 2.558e-04, -9.904e-06, 2.414e-07, -3.223e-09, 1.835e-11, 0.0),
}  # fmt: skip

ELEMENTS = {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
