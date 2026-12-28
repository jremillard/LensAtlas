"""US9411131B2/embodiment-2: miniature camera lens, 6 elements, 3.413 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.413 / 1.8
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.50963, 0.568964, (1.565, 58)),  # 1
    (-3.51561, 0.05, None),
    (0.0, 0.0, None),  # 3: stop
    (2.01607, 0.3, (1.583, 30.2)),
    (1.54652, 0.398957, None),  # 5
    (-3.99377, 0.3, (1.607, 26.6)),
    (8.52472, 0.08416, None),
    (2.95353, 0.538632, (1.565, 58)),
    (9.03169, 0.349315, None),
    (-3.25208, 0.600074, (1.565, 58)),  # 10
    (-0.90371, 0.230119, None),
    (2.22779, 0.338893, (1.535, 56.3)),
    (0.7936, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.350082, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (7.663653, -2.69435e-02, -1.52293e-02, -9.33469e-04, 5.79014e-04, 0.0, 0.0),
    2: (-18.580645, 3.06526e-03, -1.8668e-02, 5.31079e-03, 4.28617e-04, 0.0, 0.0),
    4: (-6.91172, 1.56971e-02, 3.35863e-02, -1.69494e-02, 9.55222e-03, 0.0, 0.0),
    5: (-6.557115, -5.93648e-02, -3.64655e-02, -4.61949e-03, -9.96357e-03, 0.0, 0.0),
    6: (4.636087, 9.00158e-03, -1.25058e-01, 1.83735e-02, 7.59744e-03, 0.0, 0.0),
    7: (45.250384, 4.37443e-03, 1.33138e-02, 7.68141e-04, -2.4254e-03, 0.0, 0.0),
    8: (-20.811197, -1.72116e-02, 1.47639e-02, 6.20169e-03, -4.60705e-03, 6.03771e-04, -4.19498e-04),
    9: (4.997597, -2.58806e-02, -5.85526e-03, -6.59853e-04, 1.35483e-04, 0.0, 0.0),
    10: (-14.64254, 3.03415e-02, -1.91324e-03, -5.44524e-03, 7.18489e-04, 1.91385e-04, -2.08806e-04),
    11: (-3.544772, -5.26438e-02, 2.21232e-02, 3.04269e-03, 2.56288e-04, 0.0, 0.0),
    12: (-5.585119, -7.68392e-02, 1.00661e-02, 9.26237e-04, -7.84977e-04, 1.95598e-04, -1.66487e-05),
    13: (-4.296935, -6.14201e-02, 1.41296e-02, -3.65526e-03, 1.61755e-04, 4.75423e-05, -4.80748e-06),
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
