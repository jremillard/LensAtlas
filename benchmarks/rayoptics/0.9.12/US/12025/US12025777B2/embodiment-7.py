"""US12025777B2/embodiment-7: wide-angle lens, 8 elements, 3.82 mm, f/1.67. RayOptics 0.9.12.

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
EPD = 3.82 / 1.67
HALF_FIELD = 47.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-9.533, 0.7, (1.566, 37.4)),  # 1
    (-9.489, 0.442, None),
    (0.0, -0.214, None),  # 3: stop
    (3.096, 0.572, (1.545, 56.1)),
    (-30.402, 0.035, None),  # 5
    (4.058, 0.25, (1.65, 21.5)),
    (3.629, 0.495, None),
    (-23.734, 0.325, (1.679, 18.4)),
    (7.002, 0.03, None),
    (4.847, 0.634, (1.544, 56)),  # 10
    (46.829, 0.382, None),
    (12.703, 0.385, (1.566, 37.4)),
    (17.097, 0.03, None),
    (2.062, 0.42, (1.544, 56)),
    (4.351, 0.715, None),  # 15
    (1.739, 0.435, (1.566, 37.4)),
    (1.025, 0.478, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.173, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (16.294, -3.9595e-03, 3.7978e-03, 1.1368e-04, -2.4484e-04, 7.3715e-05, -7.8289e-06, 0.0, 0.0, 0.0),
    2: (-24.687, -5.7937e-03, 1.4129e-02, -6.5608e-03, 4.4328e-03, -1.8094e-03, 3.7926e-04, 0.0, 0.0, 0.0),
    4: (-0.61157, -1.449e-02, 1.0794e-02, -1.9353e-02, 2.1807e-02, -1.3164e-02, 3.5604e-03, 0.0, 0.0, 0.0),
    5: (16.578, -9.4262e-02, 1.271e-01, -1.5313e-01, 1.2059e-01, -5.6541e-02, 1.3355e-02, -7.0088e-04, 0.0, 0.0),
    6: (-26.804, -1.8451e-02, 7.1191e-02, -6.9586e-02, 3.2522e-02, -5.2418e-03, -1.4015e-03, 4.9097e-04, 0.0, 0.0),
    7: (-8.0747, 4.03e-03, -3.012e-02, 7.7634e-02, -1.078e-01, 7.3853e-02, -2.7227e-02, 4.1802e-03, 0.0, 0.0),
    8: (-34.01, -7.0441e-02, 2.0403e-02, -2.8696e-02, 3.017e-02, -1.7303e-02, 3.7137e-03, 0.0, 0.0, 0.0),
    9: (3.9247, -6.7568e-02, 1.5408e-02, 1.6518e-02, -1.7371e-02, 7.1276e-03, -1.0133e-03, 0.0, 0.0, 0.0),
    10: (-21.778, -1.7283e-02, 1.2445e-02, 2.0387e-03, -4.7058e-03, 1.678e-03, -1.7987e-04, 0.0, 0.0, 0.0),
    11: (-1.0, -3.0103e-02, 1.818e-02, -1.8566e-02, 1.0108e-02, -2.6321e-03, 1.6857e-04, 3.1404e-05, 0.0, 0.0),
    12: (-40.69, -2.7872e-02, 6.0496e-02, -5.0445e-02, 2.2671e-02, -6.3534e-03, 1.0196e-03, -7.4591e-05, 0.0, 0.0),
    13: (-1.0, -1.3385e-01, 1.1882e-01, -6.2936e-02, 2.0118e-02, -4.1364e-03, 5.371e-04, -3.7543e-05, 9.102e-07, 0.0),
    14: (-4.7444, 3.3176e-02, -1.8207e-02, -8.983e-03, 6.0965e-03, -2.1087e-03, 4.603e-04, -5.23e-05, 2.3052e-06, 0.0),
    15: (-1.6543, 1.2642e-01, -9.0338e-02, 2.5988e-02, -4.3704e-03, 4.7345e-04, -3.5566e-05, 1.8869e-06, -5.5926e-08, 0.0),
    16: (-7.9349, -1.4513e-01, 3.5852e-02, -7.7354e-03, 3.0236e-03, -8.9876e-04, 1.5328e-04, -1.4921e-05, 7.8371e-07, -1.7381e-08),
    17: (-3.1704, -1.2164e-01, 6.0297e-02, -2.1148e-02, 5.0215e-03, -8.0086e-04, 8.417e-05, -5.5629e-06, 2.0867e-07, -3.3771e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
