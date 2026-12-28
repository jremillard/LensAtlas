"""US12687701B2/embodiment-1: wide-angle lens, 7 elements, 6.234 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 6.234 / 1.65
HALF_FIELD = 50.845

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -6.424, None),  # 1: stop
    (-16.023, 0.7, (1.7738, 47.17)),
    (12.132, 2.61, None),
    (-5.645, 3.994, (1.497, 81.59)),
    (-7.421, 0.067, None),  # 5
    (13.942, 3.843, (1.6131, 60.61)),
    (-14.861, 2.623, None),
    (11.429, 5.7, (1.497, 81.59)),
    (-7.0, 0.0, None),
    (-7.0, 0.5, (1.7283, 28.31)),  # 10
    (19.0, 0.08, None),
    (22.062, 3.312, (1.5831, 59.46)),
    (-6.626, 0.08, None),
    (4.799, 0.919, (1.8514, 40.07)),
    (3.587, 3.2, None),  # 15
    (0.0, 0.9, (1.5168, 64.21)),
    (0.0, 1.425, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-26.508, 7.3873e-03, -9.7626e-04, 9.053e-05, -5.6111e-06, 2.1119e-07, -4.2039e-09, 3.1717e-11),
    3: (-33.244, 1.1392e-02, -7.9261e-04, -3.9574e-05, 2.3133e-05, -2.9773e-06, 1.7494e-07, -3.9969e-09),
    12: (0.54548, 1.2602e-03, -9.1271e-05, 5.31e-06, -1.8663e-07, 4.4992e-09, -6.4473e-11, 3.4925e-13),
    13: (-4.0285, 1.411e-03, -4.9707e-05, -1.8127e-06, 3.0164e-07, -1.1068e-08, 1.6307e-10, -8.6158e-13),
    14: (-0.94302, -7.0411e-03, 5.2464e-04, -3.6688e-05, 1.7681e-06, -4.6739e-08, 5.5099e-10, -1.5478e-12),
    15: (-3.9032, -4.143e-03, 4.0329e-04, -3.0499e-05, 1.4832e-06, -3.7018e-08, 3.3935e-10, 6.4261e-13),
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
