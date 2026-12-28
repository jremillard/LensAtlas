"""US12782681B2/example-3: wide-angle lens, 6 elements, 2.94 mm, f/2.57. RayOptics 0.9.12.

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
EPD = 2.94 / 2.57
HALF_FIELD = 52.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.428, 0.5, (1.53504, 55.7)),  # 1
    (-6.165, 0.63, None),
    (0.0, 0.15, None),  # 3: stop
    (-7.628, 1.07, (1.53504, 55.7)),
    (-1.815, -0.08, None),  # 5
    (0.0, 0.18, None),
    (7.545, 1.25, (1.53504, 55.7)),
    (-2.571, 0.27, None),
    (-1.727, 0.4, (1.6707, 19.3)),
    (-5.353, 0.17, None),  # 10
    (2.612, 0.65, (1.53496, 55.8)),
    (2.704, 0.28, None),
    (1.75, 0.6, (1.6252, 25.4)),
    (1.626, 0.52, None),
    (0.0, 0.5, (1.51633, 64.1)),  # 15
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.0, 6.03286e-02, -1.75332e-02, 3.69655e-03, -4.24181e-04, 2.00824e-05),
    2: (0.0, 1.54097e-01, -3.00773e-02, -3.29964e-03, 9.9922e-03, -1.95079e-03),
    4: (0.0, -5.7351e-02, -1.43112e-02, -3.70522e-02, 0.0, 0.0),
    5: (0.0, -6.58922e-03, -2.69578e-02, 1.03067e-02, 0.0, 0.0),
    7: (0.0, 1.85376e-02, -2.89351e-02, 1.98658e-02, -3.56162e-03, 0.0),
    8: (0.0, -5.62447e-02, 3.67543e-02, -1.44583e-02, 3.60593e-03, 0.0),
    9: (0.0, -4.12051e-02, 1.08458e-01, -3.95017e-02, 5.66188e-03, 0.0),
    10: (0.0, -6.1566e-02, 6.82598e-02, -1.82649e-02, 1.61523e-03, 0.0),
    11: (0.0, -6.15071e-02, 5.55664e-03, -7.48021e-04, 0.0, 0.0),
    12: (0.0, -4.30437e-02, -1.47047e-03, -1.26674e-08, 0.0, 0.0),
    13: (-2.66556, -8.92747e-02, 9.67091e-03, -1.97026e-04, 4.59495e-06, -1.29352e-06),
    14: (-1.212, -9.83604e-02, 1.78466e-02, -1.72373e-03, 8.43631e-05, -1.71442e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(lens).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
