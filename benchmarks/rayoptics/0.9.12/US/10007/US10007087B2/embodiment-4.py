"""US10007087B2/embodiment-4: miniature camera lens, 3 elements, 3.561 mm, f/1. RayOptics 0.9.12.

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
EPD = 3.561 / 1
HALF_FIELD = 32.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.771079733, 8.0, (1.661, 20.4)),  # 1
    (2.285277844, 9.861, None),
    (0.0, 0.0, None),  # 3: stop
    (12.23230388, 5.162, (1.565, 58)),
    (-6.68553245, 1.487, None),  # 5
    (3.148119285, 4.059, (1.565, 58)),
    (-7.977826284, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.4601079, 1.342732e-06, 1.341831e-06, 3.379029e-08, -4.453782e-10),
    2: (-1.013778, 1.28773e-03, 8.779448e-04, -6.194228e-05, 1.906671e-06),
    4: (-3.164093, -2.774738e-03, -5.294422e-04, 9.450076e-05, -1.45191e-05),
    5: (1.981918, -6.109795e-03, 6.966166e-04, -5.164368e-05, 1.756319e-06),
    6: (-4.089028, 6.555851e-03, -6.57612e-04, 4.888218e-05, -2.427845e-06),
    7: (3.866888, 2.171782e-02, -3.053274e-03, 1.629365e-04, -2.279936e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
