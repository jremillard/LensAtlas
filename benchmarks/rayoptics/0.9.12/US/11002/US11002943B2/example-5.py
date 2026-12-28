"""US11002943B2/example-5: miniature camera lens, 7 elements, 3.95 mm, f/1.58. RayOptics 0.9.12.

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
EPD = 3.95 / 1.58
HALF_FIELD = 38.735

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.951165, 0.448752, (1.546, 56.114)),  # 1
    (3.115162, 0.125992, None),
    (2.868611, 0.575289, (1.546, 56.114)),
    (-12.9825, 0.018563, None),
    (4.506414, 0.185629, (1.679, 19.236)),  # 5: stop
    (2.196855, 0.519693, None),
    (-2108.87, 0.279556, (1.679, 19.236)),
    (-6755.44, 0.171507, None),
    (3.113522, 0.273438, (1.546, 56.114)),
    (3.267187, 0.241671, None),  # 10
    (3.22281, 0.364954, (1.679, 19.236)),
    (2.538835, 0.143764, None),
    (1.445077, 0.51219, (1.537, 53.955)),
    (1.27, 0.250094, None),
    (0.0, 0.11, (1.5187, 64.1664)),  # 15
    (0.0, 0.597851, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-7.5279, 8.57e-02, -1.05e-01, 5.28e-02, -2.56e-02, -2.21e-02, 3.79e-02, -1.66e-02, 2.3e-03, 0.0),
    2: (-19.893, -1.42e-02, -1.337e-01, 6.82e-02, 6.21e-02, -7.83e-02, 3.06e-02, -3.1e-03, -6e-04, 0.0),
    3: (-0.0142, -4.49e-02, -4.18e-02, -1.47e-02, 1.136e-01, 1.2e-02, -1.333e-01, 8.92e-02, -1.93e-02, 0.0),
    4: (0.0, 2.81e-02, -1.89e-01, 2.76e-01, -8.08e-02, -2.297e-01, 2.908e-01, -1.382e-01, 2.4e-02, 0.0),
    5: (-6.2325, -7.63e-02, -5.4e-03, -7.95e-02, 6.054e-01, -1.1875e+00, 1.107e+00, -5.047e-01, 9.12e-02, 0.0),
    6: (0.4782, -1.15e-01, 1.396e-01, -2.676e-01, 5.637e-01, -7.991e-01, 6.898e-01, -3.25e-01, 6.82e-02, 0.0),
    7: (0.0, -1.88e-02, -7.72e-02, 7.17e-02, 1.84e-02, -8.1e-02, 2.25e-02, 2.77e-02, -1.39e-02, 0.0),
    8: (0.0, -1.27e-02, -1.356e-01, 8.37e-02, 7.81e-02, -1.502e-01, 8.47e-02, -1.63e-02, 0.0, 0.0),
    9: (-49.08, 1.815e-01, -3.205e-01, 2.837e-01, -2.161e-01, 1.317e-01, -5.95e-02, 1.58e-02, -1.7e-03, 0.0),
    10: (-5.4303, -2.05e-02, 2.5e-02, -1.003e-01, 1.046e-01, -6.24e-02, 2.22e-02, -4.3e-03, 3e-04, 0.0),
    11: (-1.136, 3.14e-02, -2.615e-01, 3.261e-01, -2.695e-01, 1.33e-01, -3.69e-02, 5.3e-03, -3e-04, 0.0),
    12: (0.0272, -1.293e-01, 2.41e-02, 5e-05, -1.23e-02, 8.5e-03, -2.4e-03, 3e-04, -2e-05, 0.0),
    13: (-0.8, -5.247e-01, 2.994e-01, -1.227e-01, 4.14e-02, -1.08e-02, 2e-03, -2e-04, 2e-05, -4e-07),
    14: (-1.3207, -3.666e-01, 2.425e-01, -1.248e-01, 4.68e-02, -1.21e-02, 2e-03, -2e-04, 1e-05, -3e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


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
