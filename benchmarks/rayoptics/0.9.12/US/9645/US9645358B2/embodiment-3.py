"""US9645358B2/embodiment-3: miniature camera lens, 6 elements, 4.569 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 4.569 / 1.8
HALF_FIELD = 40.013

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 1.0, None),  # 1: stop
    (0.0, -0.447, None),
    (2.129178719, 0.635, (1.565, 58)),
    (15.77915859, 0.145, None),
    (4.816915274, 0.23, (1.65, 21.4)),  # 5
    (2.500055121, 0.544, None),
    (-71.17282875, 0.604, (1.565, 58)),
    (-3.053572928, 0.135, None),
    (-2.04825357, 0.23, (1.565, 54.5)),
    (-4.018506261, 0.654, None),  # 10
    (6.834638084, 0.758, (1.544, 55.9)),
    (-2.469632806, 0.551, None),
    (-2.873617191, 0.403, (1.543, 56.5)),
    (2.652866815, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),  # 15
    (0.0, 0.321, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.1676846, 1.909695e-03, 2.404175e-03, -1.68929e-03, 1.138219e-03, 0.0, 0.0),
    4: (-30.03059, -9.001132e-03, 1.16053e-02, -2.079612e-03, -3.374075e-04, 0.0, 0.0),
    5: (-50.0, -1.946733e-02, 1.897947e-02, -1.361008e-04, -3.1408e-03, 0.0, 0.0),
    6: (-9.286212, 1.446702e-02, 2.190639e-02, -5.394034e-03, 2.175819e-03, 0.0, 0.0),
    7: (42.76897, -3.480237e-02, -9.682224e-03, -1.589135e-03, -1.107965e-05, 0.0, 0.0),
    8: (3.028528, 5.313816e-03, 5.38902e-04, -2.91045e-03, 9.385948e-04, 0.0, 0.0),
    9: (-2.819481, 1.125978e-02, 3.844265e-03, 1.110065e-03, -7.760045e-04, 0.0, 0.0),
    10: (-1.535629, -1.964083e-03, 2.798811e-03, 4.612556e-04, -8.249316e-06, 0.0, 0.0),
    11: (-37.32139, -6.726646e-03, 2.37051e-04, -8.400961e-05, -2.744622e-05, -1.586038e-06, 5.799037e-07),
    12: (-7.329203, 7.049072e-04, 1.961292e-04, -8.302125e-05, -3.002794e-06, 4.065938e-07, 1.487783e-07),
    13: (-0.2081542, -5.953699e-03, 2.174518e-04, 1.848253e-04, 1.482995e-05, 8.081791e-08, -1.563325e-07),
    14: (-16.73806, -1.204394e-02, 9.0759e-04, -7.201617e-05, -2.028955e-06, 9.891049e-08, -4.86052e-09),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
