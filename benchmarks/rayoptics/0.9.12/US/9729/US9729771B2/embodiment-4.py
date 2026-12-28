"""US9729771B2/embodiment-4: miniature camera lens, 3 elements, 2.413 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 2.413 / 2.2
HALF_FIELD = 36.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.851312071, 0.495164789, (1.535, 56.07)),  # 1
    (2.24, 0.132891037, None),
    (0.0, 0.281052598, None),  # 3: stop
    (-1.129309605, 0.334690731, (1.643, 22.47)),
    (-1.84, 0.221643734, None),  # 5
    (1.114126731, 0.505618418, (1.544, 56.09)),
    (1.33, 0.118863173, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.60007552, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.122106, -6.4332e-04, -2.58026e-02, 1.00186e+00, -4.23805e+00, 9.91922e+00, -1.17917e+01, 8.8741e+00),
    2: (14.5448, -9.87186e-02, 2.63247e+00, -5.88099e+01, 5.75648e+02, -3.00096e+03, 7.91934e+03, -8.51578e+03),
    4: (0.853809, -7.81909e-01, -8.49939e-01, 3.03407e+01, -3.11976e+02, 1.45641e+03, -2.89774e+03, 1.35594e+03),
    5: (0.448992, -1.6931e+00, 5.85139e+00, -1.67037e+01, 2.77661e+01, -5.4662e+00, -2.59816e+01, 1.43091e+01),
    6: (-14.4104, -7.9092e-01, 4.9829e-01, 2.9354e-01, -3.15288e-01, -9.6693e-02, 1.67006e-01, -4.43712e-02),
    7: (-3.6109, -5.19895e-01, 4.24519e-01, -3.12444e-01, 1.42703e-01, -2.76209e-02, -3.11872e-03, 1.34499e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
