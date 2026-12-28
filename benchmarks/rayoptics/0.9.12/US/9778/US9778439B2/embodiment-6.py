"""US9778439B2/embodiment-6: miniature camera lens, 3 elements, 1.377 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 1699.7
STOP = 1
EPD = 1.377 / 2.2
HALF_FIELD = 42.965

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.01538, None),  # 1: stop
    (0.99946, 0.4573, (1.544, 56.09)),
    (-1.1686, 0.19045, None),
    (-0.25709, 0.13506, (1.642, 22.46)),
    (-0.38562, 0.01416, None),  # 5
    (0.97546, 0.56104, (1.544, 56.09)),
    (1.37305, 0.07384, None),
    (0.0, 0.12465, (1.517, 64.13)),
    (0.0, 0.38525, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1110676, -7.777283e-01, 9.284607e+00, -3.220373e+02, 3.948275e+03, -1.21094e+04, -2.741079e+05, 3.28017e+06, -1.301966e+07, 1.330408e+07),
    3: (-49.13818, -5.903434e+00, 6.822082e+01, -1.122836e+03, 1.281233e+04, -8.266124e+04, 2.729844e+05, -3.636673e+05, 4.434106e+03, -7.527641e+03),
    4: (-3.233806, -1.01084e+01, 1.376425e+02, -4.899302e+02, -2.040256e+03, 3.271959e+04, -1.990539e+05, 6.940099e+05, -1.236418e+06, 7.54285e+05),
    5: (-2.778199, -4.870049e+00, 9.27163e+01, -8.091214e+02, 6.865803e+03, -4.071413e+04, 1.376721e+05, -2.386238e+05, 1.855731e+05, -7.965808e+04),
    6: (-59.22462, -5.911731e-01, 8.256159e+00, -1.581175e+02, 1.501177e+03, -8.705582e+03, 3.102656e+04, -6.421165e+04, 6.634256e+04, -2.216931e+04),
    7: (-5.226612, -1.097345e+00, 4.22037e+00, -1.423107e+01, 3.088007e+01, -4.231811e+01, 3.389354e+01, -1.419487e+01, 2.886692e+00, -6.863467e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
