"""US12560782B2/embodiment-1: wide-angle lens, 7 elements, 4.53 mm, f/1.8718. RayOptics 0.9.12.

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
EPD = 4.53 / 1.8718
HALF_FIELD = 50.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.2287, 0.6, (1.777, 49.6)),  # 1
    (4.5548, 4.9502, None),
    (-3.3431, 1.6907, (1.601, 30.4)),
    (-6.6665, 0.1, None),
    (6.2933, 2.1939, (1.618, 26.3)),  # 5
    (-36.9517, 0.1906, None),
    (-24.3693, 1.3176, (1.623, 60.3)),
    (-12.5741, 0.0, None),
    (0.0, 0.3, None),  # 9: stop
    (8.2508, 2.8899, (1.618, 60.6)),  # 10
    (-3.99, 0.6, (1.749, 28.1)),
    (6.6444, 0.1, None),
    (7.7338, 1.6902, (1.65, 55.5)),
    (-10.2819, 2.7218, None),
    (0.0, 0.4, (1.519, 64.2)),  # 15
    (0.0, 0.55, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 3.8036, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.26022, 2.59351e-03, -1.10782e-04, 5.54083e-07, 0.0),
    4: (-2.71647, 2.46173e-03, -2.47393e-05, -6.16987e-07, 0.0),
    5: (-0.204937, -1.65008e-05, 2.58956e-05, 7.87004e-08, 0.0),
    6: (-58.7526, -1.57045e-04, 6.35081e-05, -1.02142e-06, 0.0),
    13: (0.0, 2.44654e-04, 2.80354e-05, -7.33986e-07, 4.00308e-08),
    14: (0.0, 1.10893e-03, 3.28342e-05, 2.71772e-07, 4.64438e-08),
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
