"""US12560782B2/embodiment-4: wide-angle lens, 7 elements, 4.461 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 4.461 / 1.8
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.3708, 0.6, (1.777, 49.6)),  # 1
    (4.5113, 5.114, None),
    (-3.5483, 1.6447, (1.877, 31.1)),
    (-7.1741, 0.2664, None),
    (6.9348, 2.0886, (1.713, 27.7)),  # 5
    (-30.01, 0.6818, None),
    (-19.4052, 0.8931, (1.542, 69)),
    (-10.7718, 0.0, None),
    (0.0, 0.3, None),  # 9: stop
    (8.5417, 3.1464, (1.607, 58)),  # 10
    (-4.2751, 0.6, (1.749, 25.7)),
    (7.7675, 0.1006, None),
    (10.2983, 1.4257, (1.735, 47.1)),
    (-10.5262, 2.7218, None),
    (0.0, 0.4, (1.519, 64.2)),  # 15
    (0.0, 0.55, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 3.5669, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.41513, 2.91518e-03, -1.23618e-04, 1.81365e-06, -5.62274e-08),
    4: (-2.61666, 2.47729e-03, -2.08587e-05, -1.19453e-06, 0.0),
    5: (-0.277108, -6.87241e-05, 2.69573e-05, -3.27656e-07, 0.0),
    6: (-53.7751, -1.06289e-04, 5.39755e-05, -8.91816e-07, 0.0),
    13: (0.0, 4.31147e-04, 2.95271e-05, 1.79876e-07, 0.0),
    14: (0.0, 1.10599e-03, 3.56385e-05, 1.74588e-06, 0.0),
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
