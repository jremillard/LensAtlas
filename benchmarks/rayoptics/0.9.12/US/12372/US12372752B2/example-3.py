"""US12372752B2/example-3: camera lens, 6 elements, 12.61 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 12.61 / 2.88
HALF_FIELD = 32.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.861, 1.0, (1.72916, 54.7)),  # 1
    (8.926, 1.09, None),
    (0.0, 0.55, None),  # 3: stop
    (7.814, 0.81, (2.001, 29.1)),
    (-255.281, 0.1, None),  # 5
    (-61.921, 0.4, (1.92286, 20.9)),
    (6.728, 1.52, None),
    (-10.405, 0.8, (1.6804, 18.1)),
    (-18.578, 0.69, None),
    (-7.505, 1.28, (1.6356, 23.9)),  # 10
    (-5.889, 0.12, None),
    (7.492, 1.9, (1.5439, 56)),
    (7.255, 4.187313, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -1.16579e-02, 9.234e-04, -1.96407e-04, 3.26667e-05, -5.02605e-06, 0.0),
    9: (0.0, -1.19318e-02, 7.01526e-04, 7.06491e-05, -1.24604e-05, 5.15017e-07, 0.0),
    10: (0.0, -2.01834e-04, -1.54371e-04, 3.25581e-05, -1.09711e-06, -2.61832e-09, 0.0),
    11: (0.0, 1.50168e-03, -3.40868e-05, -1.74033e-05, 1.74869e-06, -4.27577e-08, 0.0),
    12: (0.0, -6.28654e-03, 7.04829e-05, 1.06047e-05, -5.31978e-07, 9.95925e-09, -6.85704e-11),
    13: (0.0, -6.57786e-03, 2.21104e-04, -7.14307e-06, 1.69631e-07, -2.34045e-09, 1.30153e-11),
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
out["bf"] = first_order(lens).bfl
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
