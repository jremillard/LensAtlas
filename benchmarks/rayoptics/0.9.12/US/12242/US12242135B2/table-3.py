"""US12242135B2/table-3: camera lens, 6 elements, 10.534 mm, f/1.6406. RayOptics 0.9.12.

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
EPD = 10.534 / 1.6406
HALF_FIELD = 29.325

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-28.092, 1.0, (1.552, 75.5)),  # 1
    (28.957, 2.24, None),
    (-8.0, 2.8, (1.778, 47.2)),
    (-12.976, 3.383, None),
    (0.0, 0.03, None),  # 5: stop
    (12.706, 2.8, (1.595, 68.6)),
    (-41.239, 1.913, None),
    (10.508, 2.83, (1.777, 49.5)),
    (-122.303, 1.082, None),
    (-23.868, 1.068, (1.76, 25)),  # 10
    (8.147, 0.68, None),
    (11.511, 2.8, (1.777, 49.5)),
    (-64.971, 2.722, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.55, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 5.659, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.09881809, 7.53568e-04, 4.31084e-06, -2.453584e-08),
    4: (0.7777624, 5.706888e-04, 3.752684e-06, 7.155995e-09),
    12: (0.0004252814, 6.576068e-06, -4.022184e-09, 4.084082e-09),
    13: (0.0007288455, 1.581817e-05, -1.540529e-07, 1.929469e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
