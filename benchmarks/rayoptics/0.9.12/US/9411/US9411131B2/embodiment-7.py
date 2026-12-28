"""US9411131B2/embodiment-7: miniature camera lens, 6 elements, 3.42 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 3.42 / 1.7
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.2866, 0.469119, (1.565, 58)),  # 1
    (-5.99538, 0.05, None),
    (0.0, 0.0, None),  # 3: stop
    (1.76211, 0.3, (1.583, 30.2)),
    (1.43853, 0.640983, None),  # 5
    (-4.76534, 0.3, (1.607, 26.6)),
    (4.1608, 0.05, None),
    (3.57443, 0.978416, (1.565, 58)),
    (-6.73755, 0.189064, None),
    (-2.10986, 0.78978, (1.565, 58)),  # 10
    (-1.1401, 0.05, None),
    (1.16736, 0.519417, (1.565, 54.5)),
    (0.78985, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.756036, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (12.466473, 1.89736e-02, -2.36261e-02, 6.05381e-03, -3.53279e-03, 0.0, 0.0),
    2: (-50.0, 2.07038e-02, -2.14762e-02, 3.51469e-03, 1.39755e-04, 0.0, 0.0),
    4: (-5.0659, -1.08458e-02, 6.86963e-03, -1.95561e-02, 1.64355e-02, 0.0, 0.0),
    5: (-4.806836, -2.96702e-02, -2.15468e-02, -7.60562e-03, 1.6502e-03, 0.0, 0.0),
    6: (8.283914, -7.08836e-02, -2.75883e-02, -2.86113e-02, -7.25414e-03, 0.0, 0.0),
    7: (-33.99858, -2.02957e-02, 6.76633e-04, -8.97272e-04, -6.57999e-05, 0.0, 0.0),
    8: (-20.538144, -1.77104e-02, 5.14043e-03, 3.98472e-03, -1.89812e-03, 5.56875e-04, -6.46369e-05),
    9: (-20.871821, 1.79039e-02, -1.03788e-02, -1.18451e-03, -2.56206e-04, 0.0, 0.0),
    10: (-16.561281, 1.97141e-03, 1.10928e-02, -5.13939e-03, -6.88328e-04, 5.40237e-04, -1.27675e-04),
    11: (-2.333164, -3.34938e-02, 4.34909e-03, -1.06711e-03, 6.17426e-04, 0.0, 0.0),
    12: (-3.517746, -3.66543e-02, 7.59381e-03, 3.73524e-04, -8.93901e-04, 1.88845e-04, -1.19886e-05),
    13: (-3.031012, -4.76207e-02, 1.56733e-02, -3.60832e-03, 1.10151e-04, 4.77665e-05, -4.02102e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
