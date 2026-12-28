"""US12560782B2/embodiment-5: wide-angle lens, 7 elements, 4.495 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 4.495 / 1.8
HALF_FIELD = 50.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.1919, 0.6, (1.777, 49.6)),  # 1
    (4.4868, 4.9686, None),
    (-3.5939, 1.668, (1.814, 32)),
    (-7.2852, 0.1, None),
    (7.05, 1.9718, (1.754, 27.7)),  # 5
    (-30.9595, 0.6497, None),
    (-16.0765, 1.6036, (1.609, 57.8)),
    (-9.0919, 0.0, None),
    (0.0, 0.3, None),  # 9: stop
    (8.1759, 2.4946, (1.628, 55.5)),  # 10
    (-4.3502, 0.6, (1.769, 25)),
    (11.0043, 0.8, None),
    (14.0791, 1.3776, (1.603, 58.6)),
    (-11.6573, 2.7218, None),
    (0.0, 0.4, (1.519, 64.2)),  # 15
    (0.0, 0.55, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 3.2946, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.35785, 2.77907e-03, -1.34868e-04, 2.97043e-06, -1.21191e-07),
    4: (-2.56521, 2.4262e-03, -3.0919e-05, -9.42852e-07, 0.0),
    5: (-0.264203, -6.654e-05, 2.68557e-05, -7.20636e-08, 0.0),
    6: (-40.9982, -1.23359e-04, 5.81456e-05, -6.31487e-07, 0.0),
    13: (0.0, 3.10948e-04, 2.69251e-05, 1.21524e-06, 0.0),
    14: (0.0, 1.251e-03, 3.38497e-05, 1.85444e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 11, 7: 13}  # number: front surface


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
# From surface 14, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[13:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
