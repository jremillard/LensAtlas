"""US11828917B2/table-3: miniature camera lens, 8 elements, 6.697 mm, f/1.59. RayOptics 0.9.12.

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
EPD = 6.697 / 1.59
HALF_FIELD = 41.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.611, 1.27, (1.544, 56.1)),  # 1
    (13.027, 0.03, None),
    (8.424, 0.257, (1.671, 19.2)),
    (4.655, 0.49, None),
    (36.105, 0.291, (1.671, 19.2)),  # 5: stop
    (17.852, 0.102, None),
    (18.642, 0.41, (1.544, 56.1)),
    (4987.988, 0.381, None),
    (26.448, 0.3, (1.616, 25.8)),
    (17.512, 0.397, None),  # 10
    (8.811, 0.402, (1.616, 25.8)),
    (5.707, 0.451, None),
    (3.069, 0.746, (1.544, 56.1)),
    (23.84, 0.925, None),
    (-6.407, 0.4, (1.544, 56.1)),  # 15
    (4.437, 0.118, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.977501, -3.935e-03, 3.566e-02, -6.648e-02, 7.812e-02, -5.719e-02, 2.357e-02, -1.832e-03, -3.927e-03, 2.605e-03),
    2: (24.256772, -1.734e-02, 2.382e-02, -4.735e-02, 9.105e-02, -1.273e-01, 1.247e-01, -8.725e-02, 4.424e-02, -1.632e-02),
    3: (16.447043, -4.114e-02, 1.252e-01, -3.314e-01, 5.847e-01, -6.813e-01, 5.346e-01, -2.841e-01, 9.972e-02, 2.093e-02),
    4: (2.4777825, -2.548e-02, 1.177e-01, -3.338e-01, 5.15e-01, -3.284e-01, -2.047e-01, 6.032e-01, -5.729e-01, 3.107e-01),
    5: (0.0, 1.756e-04, -8.569e-02, 3.416e-01, -9.226e-01, 1.758e+00, -2.428e+00, 2.459e+00, -1.829e+00, 9.952e-01),
    6: (56.350823, -1.711e-02, 2.414e-02, -9.787e-02, 2.28e-01, -3.404e-01, 3.182e-01, -1.73e-01, 3.554e-02, 1.898e-02),
    7: (98.884228, -3.447e-02, 2.124e-01, -1.059e+00, 3.234e+00, -6.491e+00, 8.929e+00, -8.669e+00, 6.038e+00, -3.03e+00),
    8: (99.00005, -3.892e-02, 8.133e-02, -1.505e-02, -6.266e-01, 2.045e+00, -3.46e+00, 3.728e+00, -2.737e+00, 1.404e+00),
    9: (0.0, -3.305e-02, 6.005e-03, -9.955e-02, 3.424e-01, -6.687e-01, 8.536e-01, -7.539e-01, 4.727e-01, -2.123e-01),
    10: (0.0, -4.115e-02, 2.906e-02, -6.185e-02, 8.9e-02, -9.332e-02, 7.136e-02, -3.976e-02, 1.616e-02, -4.776e-03),
    11: (0.0, -8.603e-02, 9.214e-02, -8.082e-02, 5.511e-02, -3.092e-02, 1.465e-02, -5.795e-03, 1.809e-03, -4.2e-04),
    12: (-39.38114, -1.047e-01, 1e-01, -7.676e-02, 4.43e-02, -1.861e-02, 5.745e-03, -1.373e-03, 2.715e-04, -4.57e-05),
    13: (-7.365153, -2.249e-02, 1.129e-02, -2.47e-03, -2.451e-03, 2.02e-03, -7.25e-04, 1.571e-04, -2.25e-05, 2.215e-06),
    14: (23.383791, 1.202e-02, -7.542e-03, 7.938e-03, -6.811e-03, 3.202e-03, -9.29e-04, 1.797e-04, -2.41e-05, 2.286e-06),
    15: (-1.492134, -7.336e-02, 4.525e-02, -1.73e-02, 3.788e-03, -4.12e-04, 2.16e-06, 5.752e-06, -8.72e-07, 7.101e-08),
    16: (-19.10332, -6.043e-02, 3.583e-02, -1.475e-02, 4.065e-03, -7.81e-04, 1.088e-04, -1.12e-05, 8.63e-07, -4.94e-08),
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
# From surface 16, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[15:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
