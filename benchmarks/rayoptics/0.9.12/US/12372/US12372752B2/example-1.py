"""US12372752B2/example-1: camera lens, 6 elements, 13 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 13 / 2.88
HALF_FIELD = 31.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.172, 0.75, (1.788, 47.4)),  # 1
    (12.606, 0.86, None),
    (0.0, 0.42, None),  # 3: stop
    (6.266, 0.9, (1.883, 40.8)),
    (-115.141, 0.4, (1.72825, 28.5)),  # 5
    (4.413, 1.89, None),
    (-11.615, 0.8, (1.6707, 19.3)),
    (-68.826, 0.46, None),
    (-6.873, 1.25, (1.6155, 25.8)),
    (-4.882, 0.61, None),  # 10
    (7.239, 1.9, (1.535, 56)),
    (8.458, 5.108663, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -1.17343e-02, 6.62086e-04, 7.11821e-05, -1.57795e-05, 1.24628e-07, 0.0),
    8: (0.0, -9.33591e-03, 9.1048e-04, -5.56359e-05, 1.86493e-06, -2.51762e-08, 0.0),
    9: (0.0, 8.82669e-03, -7.18264e-04, 3.71234e-05, -8.01992e-07, 8.77474e-10, 0.0),
    10: (0.0, 3.9216e-03, 9.31874e-05, -8.10394e-06, 2.9102e-07, -2.38551e-09, 0.0),
    11: (0.0, -7.49451e-03, 3.07261e-04, -5.64465e-06, 9.78774e-10, 1.44863e-09, -1.61988e-11),
    12: (0.0, -6.85204e-03, 2.8222e-04, -1.01045e-05, 2.47381e-07, -3.2854e-09, 1.78261e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 5}  # number: front surface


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
out["bf"] = first_order(lens).bfl
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
