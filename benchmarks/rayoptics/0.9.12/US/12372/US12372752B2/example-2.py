"""US12372752B2/example-2: camera lens, 6 elements, 12.61 mm, f/2.88. RayOptics 0.9.12.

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
    (8.823, 1.15, (1.883, 40.8)),  # 1
    (16.892, 2.16, None),
    (0.0, 0.52, None),  # 3: stop
    (6.147, 0.91, (2.001, 29.1)),
    (-25.011, 0.1, None),  # 5
    (-14.102, 0.4, (1.92286, 20.9)),
    (5.154, 1.5, None),
    (-45.358, 0.8, (1.6707, 19.3)),
    (-357.393, 0.57, None),
    (-255.281, 1.25, (1.6391, 23.5)),  # 10
    (-11.726, 0.15, None),
    (6.2, 1.9, (1.5439, 56)),
    (6.564, 4.817244, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -4.2682e-03, 1.7777e-03, -2.26805e-04, 1.4259e-05, -3.72229e-07, 0.0),
    9: (0.0, -1.10581e-02, 2.37005e-03, -2.13564e-04, 9.92956e-06, -1.98013e-07, 0.0),
    10: (0.0, -2.65169e-03, 3.87732e-04, -3.29307e-05, 1.5118e-06, -2.70444e-08, 0.0),
    11: (0.0, 1.51347e-03, -3.58082e-04, 3.04816e-05, -1.03923e-06, 1.28063e-08, 0.0),
    12: (0.0, -7.34033e-03, 2.53991e-05, 1.97107e-05, -1.02262e-06, 2.13649e-08, -1.76667e-10),
    13: (0.0, -6.88663e-03, 1.95188e-04, -4.24138e-06, 3.40242e-08, 7.1716e-10, -1.74573e-11),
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
