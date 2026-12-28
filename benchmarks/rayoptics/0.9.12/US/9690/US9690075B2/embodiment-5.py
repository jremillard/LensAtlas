"""US9690075B2/embodiment-5: wide-angle lens, 6 elements, 3.834 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.834 / 2
HALF_FIELD = 45.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.10356, None),  # 1: stop
    (3.57498, 0.758312, (1.565, 58)),
    (-53.4333, 0.471758, None),
    (-2.4984, 0.230001, (1.65, 21.4)),
    (-7.84943, 0.06734, None),  # 5
    (4.1449, 0.523309, (1.565, 54)),
    (6.53253, 0.132353, None),
    (2.50246, 0.528856, (1.565, 58)),
    (6.90473, 0.670149, None),
    (8.53489, 0.600003, (1.607, 26.6)),  # 10
    (-1.50648, 0.353614, None),
    (-4.02388, 0.345731, (1.632, 23.4)),
    (1.48248, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.308573, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-20.307921, 4.44977e-02, -4.06523e-02, 2.23651e-02, -1.03457e-02, 0.0, 0.0),
    3: (49.908153, -2.58174e-02, -2.32404e-02, 5.79528e-03, -7.19697e-03, 0.0, 0.0),
    4: (-4.229147, -2.32121e-02, -4.35672e-02, -3.43492e-03, -2.37846e-03, 0.0, 0.0),
    5: (24.583356, -4.27728e-03, -9.33349e-03, -8.54537e-03, 3.12035e-03, 0.0, 0.0),
    6: (-25.001967, -2.25266e-03, -8.64103e-03, 2.93351e-03, -1.93581e-03, 0.0, 0.0),
    7: (-12.821488, -4.58218e-02, -7.95743e-03, 5.21564e-03, -1.55447e-03, 0.0, 0.0),
    8: (-6.774694, 3.66103e-03, -3.04655e-03, 6.25305e-05, 2.11192e-05, 0.0, 0.0),
    9: (-49.998611, -3.75054e-03, 1.80365e-03, 1.88218e-04, -2.07381e-04, 0.0, 0.0),
    10: (-1.786825, -3.85058e-02, -6.88251e-03, 1.53477e-03, 2.77274e-04, 1.07215e-05, -2.87685e-05),
    11: (-6.078994, -1.26197e-02, 4.01272e-04, 3.26186e-04, -7.46187e-06, -2.08707e-05, 2.63986e-06),
    12: (-42.290606, -2.98305e-02, 1.04354e-02, -3.8797e-03, -8.64244e-05, 2.16119e-04, -2.60452e-05),
    13: (-7.2226, -1.03214e-02, -7.55628e-04, 1.12212e-04, -3.71575e-07, -9.76374e-07, 2.29272e-08),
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
