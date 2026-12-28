"""US12055690B2/embodiment-2: miniature camera lens, 6 elements, 3.38 mm, f/2.75. RayOptics 0.9.12.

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
EPD = 3.38 / 2.75
HALF_FIELD = 37.995

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.04, None),  # 1: stop
    (2.806, 1.2, (1.5496, 45.59)),
    (-1.708, 0.05, None),
    (-2.414, 0.3, (1.6278, 23.49)),
    (4.564, 0.24, None),  # 5
    (4.812, 0.3, (1.6713, 19.24)),
    (57.397, 0.154, None),
    (-2.029, 0.58, (1.5954, 29.47)),
    (-2.479, 0.209, None),
    (1.875, 0.348, (1.5443, 48.92)),  # 10
    (-34.218, 0.21, None),
    (1.281, 0.3, (1.6713, 19.24)),
    (0.685, 0.342, None),
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.61, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -2.2405e-02, 4.8926e-02, -8.2425e-01, 7.5564e+00, -4.7745e+01, 1.9825e+02, -5.1169e+02, 7.3703e+02, -4.4989e+02),
    3: (0.0, 5.7106e-02, 5.2334e-01, -6.9739e+00, 3.2472e+01, -8.7179e+01, 1.4379e+02, -1.4407e+02, 8.0514e+01, -1.9174e+01),
    4: (0.0, -1.4477e-02, 7.5845e-01, -8.141e+00, 3.4638e+01, -8.7291e+01, 1.3637e+02, -1.3016e+02, 6.922e+01, -1.5495e+01),
    5: (0.0, -8.8796e-02, 1.0868e-01, -6.849e-01, 1.4758e+00, -2.1093e+00, 1.8587e+00, -1.1526e+00, 5.1708e-01, -1.1163e-01),
    6: (0.0, 1.2899e-01, -1.4069e+00, 4.0103e+00, -8.1973e+00, 1.1483e+01, -1.1082e+01, 6.7229e+00, -2.131e+00, 2.423e-01),
    7: (0.0, 5.3782e-01, -1.9063e+00, 3.33e+00, -3.9306e+00, 2.9961e+00, -1.4049e+00, 4.1034e-01, -8.3941e-02, 1.136e-02),
    8: (0.0, 4.5299e-01, -5.5031e-01, -3.5613e-01, 1.848e+00, -2.7435e+00, 2.6294e+00, -1.6905e+00, 6.2809e-01, -9.8789e-02),
    9: (0.0, -3.1105e-01, 7.151e-01, -1.6733e+00, 2.9788e+00, -3.8486e+00, 3.4199e+00, -1.8993e+00, 5.8194e-01, -7.4495e-02),
    10: (0.0, 1.06e-01, -2.4267e-01, 2.2448e-03, 1.6947e-01, -1.5479e-01, 6.7317e-02, -1.543e-02, 1.7384e-03, -7.263e-05),
    11: (0.0, 8.8176e-01, -1.6062e+00, 1.6651e+00, -1.1741e+00, 5.7579e-01, -1.9332e-01, 4.2237e-02, -5.3437e-03, 2.9373e-04),
    12: (-2.1697, -3.2503e-01, -4.5805e-02, 2.4218e-01, -1.6619e-01, 5.5056e-02, -9.7218e-03, 8.5474e-04, -2.3467e-05, -1.1145e-06),
    13: (-3.1761, -2.9734e-01, 2.1931e-01, -1.0354e-01, 3.1328e-02, -5.0309e-03, 2.2576e-05, 1.4e-04, -2.1908e-05, 1.1041e-06),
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
