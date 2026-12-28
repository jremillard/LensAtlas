"""US9335519B2/embodiment-8: miniature camera lens, 6 elements, 3.41 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.41 / 2
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.00295, 0.420497, (1.607, 26.6)),  # 1
    (1.87533, 0.511223, None),
    (1.79755, 0.886934, (1.64, 23.3)),
    (1.35544, 0.05, None),
    (1.40401, 0.744021, (1.565, 58)),  # 5
    (7.713, 0.084074, None),
    (0.0, 0.468038, None),  # 7: stop
    (-1.6021, 0.622474, (1.565, 58)),
    (-1.3015, 0.05, None),
    (11.89975, 1.926079, (1.565, 58)),  # 10
    (-1.56705, 0.468349, None),
    (-1.56671, 0.237892, (1.583, 30.2)),
    (5.34744, 0.243168, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.286593, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.170689, -1.06093e-03, 1.12026e-03, -1.55188e-04, 2.73449e-05, 0.0, 0.0),
    2: (-0.755935, -1.64339e-02, 4.30502e-03, 3.04585e-04, -2.52914e-05, 0.0, 0.0),
    3: (-0.31221, -4.37922e-02, -6.14891e-03, 2.12272e-03, -3.89716e-04, 0.0, 0.0),
    4: (0.674712, -5.33095e-02, 4.69365e-02, -5.28256e-03, -2.82012e-02, 0.0, 0.0),
    5: (0.776053, -9.94125e-03, 8.0517e-02, -1.60339e-02, -2.07123e-02, 0.0, 0.0),
    6: (9.136786, -2.11946e-03, -2.6013e-02, 7.12796e-03, -6.13917e-03, 0.0, 0.0),
    8: (3.015501, -4.35593e-02, -7.14757e-03, 6.06085e-02, -4.34538e-02, -2.85753e-06, -1.10366e-06),
    9: (0.259765, 2.48924e-02, -2.15956e-02, 3.80214e-02, -1.25439e-02, -3.88522e-06, -7.39802e-06),
    10: (-5.869012, 1.40132e-02, -1.26884e-03, 1.25666e-04, 3.96348e-05, 0.0, 0.0),
    11: (-1.532661, 8.60179e-03, -6.39645e-03, 1.71707e-03, 1.91249e-04, -1.93209e-05, 6.59872e-06),
    12: (-0.556401, 3.44078e-03, 1.09159e-02, 1.607e-04, -1.5908e-04, 8.76975e-07, -1.34669e-07),
    13: (-21.298168, -3.46697e-02, 3.83764e-03, -2.21808e-04, -1.1727e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
