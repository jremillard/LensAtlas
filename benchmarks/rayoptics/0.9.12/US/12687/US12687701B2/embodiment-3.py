"""US12687701B2/embodiment-3: wide-angle lens, 7 elements, 7.003 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 7.003 / 1.65
HALF_FIELD = 49.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -5.238, None),  # 1: stop
    (-12.177, 0.459, (1.7738, 47.17)),
    (12.175, 2.139, None),
    (-5.734, 3.283, (1.497, 81.59)),
    (-7.091, 0.05, None),  # 5
    (12.423, 2.303, (1.6131, 60.61)),
    (-24.747, 4.5, None),
    (8.445, 7.477, (1.497, 81.59)),
    (-7.0, 0.0, None),
    (-7.0, 0.36, (1.7283, 28.31)),  # 10
    (19.0, 0.056, None),
    (11.24, 3.921, (1.5831, 59.46)),
    (-10.524, 0.8, None),
    (4.084, 0.655, (1.8514, 40.07)),
    (3.309, 2.754, None),  # 15
    (0.0, 0.9, (1.5168, 64.21)),
    (0.0, 0.949, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.1903, 6.3257e-03, -9.8208e-04, 1.0373e-04, -6.4862e-06, 2.0725e-07, -1.8694e-09, -3.3106e-11),
    3: (-1.4695, 6.588e-03, -6.8562e-04, -2.3205e-05, 2.0334e-05, -2.7899e-06, 1.689e-07, -3.947e-09),
    12: (-9.3975, 1.2339e-03, -8.3264e-05, 4.7342e-06, -2.5647e-07, 7.717e-09, -1.2496e-10, 1.0693e-12),
    13: (-3.0514, 1.8348e-03, -1.9236e-05, -3.5781e-06, 1.9387e-07, -6.0264e-09, 1.1212e-10, -8.2573e-13),
    14: (-1.7056, -6.7283e-03, 6.1334e-04, -3.8976e-05, 1.5488e-06, -4.128e-08, 6.7862e-10, -5.3004e-12),
    15: (-3.2312, -5.1016e-03, 4.8689e-04, -3.3914e-05, 1.3876e-06, -3.5274e-08, 5.2358e-10, -3.6088e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
