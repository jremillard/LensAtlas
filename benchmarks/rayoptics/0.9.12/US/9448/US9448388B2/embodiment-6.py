"""US9448388B2/embodiment-6: wide-angle lens, 5 elements, 3.06 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.06 / 2
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.50904, 0.796742, (1.514, 56.8)),  # 1
    (1.59356, 4.172675, None),
    (0.0, -0.36597, None),  # 3: stop
    (2.36495, 0.703695, (1.565, 58)),
    (-9.20538, 0.766828, None),  # 5
    (-3.96665, 0.773956, (1.565, 58)),
    (-3.3475, 0.128823, None),
    (-19.1128, 1.193613, (1.565, 58)),
    (-2.11807, 0.384924, None),
    (-1.36773, 0.49381, (1.65, 21.4)),  # 10
    (-3.02608, 0.1, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 1.623541, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.364446, 3.03151e-03, 3.11535e-04, 6.03641e-06, -1.90703e-05, 1.68207e-06, -4.4284e-08),
    2: (-0.797073, 2.47474e-02, 1.09227e-03, 2.11777e-03, -1.38673e-04, -2.43097e-05, 5.42793e-07),
    4: (-0.976489, 1.19749e-02, 3.29173e-03, -1.41246e-03, 2.09487e-03, -1.07114e-03, 4.80842e-05),
    5: (45.184506, 1.53107e-02, -8.8675e-03, 1.637e-02, -9.72154e-03, 1.55553e-03, 4.47459e-04),
    6: (-4.955335, -3.15766e-02, -7.36452e-03, 9.93051e-03, -1.85429e-02, 8.34169e-03, -9.07537e-04),
    7: (-4.26661, -2.02516e-02, -1.45844e-02, 1.47638e-02, -8.52821e-03, -3.64995e-05, 8.24445e-04),
    8: (-17.215386, -2.8108e-02, 1.26828e-02, -2.57367e-02, 1.81999e-02, -8.19803e-03, 1.22153e-03),
    9: (0.01572, 1.04073e-02, 4.37395e-04, -8.83115e-04, -2.21655e-04, -4.19162e-05, 5.89942e-06),
    10: (-0.56999, 2.87988e-02, -1.68233e-04, -1.52077e-04, 2.58158e-05, -6.96422e-06, 1.05801e-05),
    11: (-1.957095, 4.7895e-03, -4.65598e-04, 1.47492e-04, -1.37919e-05, 1.27305e-06, -1.66946e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
