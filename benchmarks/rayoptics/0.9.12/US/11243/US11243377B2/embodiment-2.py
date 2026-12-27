"""US11243377B2/embodiment-2: miniature camera lens, 5 elements, 3.561 mm, f/2.03. RayOptics
0.9.12.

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
EPD = 3.561 / 2.03
HALF_FIELD = 38.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.271, None),  # 1: stop
    (1.389, 0.589, (1.5439, 55.95)),
    (8.13, 0.069, None),
    (-33.862, 0.23, (1.6614, 20.41)),
    (5.095, 0.29, None),  # 5
    (4.461, 0.245, (1.6614, 20.41)),
    (4.481, 0.43, None),
    (-9.6, 0.705, (1.5439, 55.95)),
    (-1.534, 0.329, None),
    (2.465, 0.349, (1.5348, 55.69)),  # 10
    (0.867, 0.407, None),
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.40108, 8.85574e-02, 2.27518e-01, -1.87981e+00, 8.58634e+00, -2.45154e+01, 4.38153e+01, -4.77821e+01, 2.89833e+01, -7.50386e+00),
    3: (-91.4171, -1.24792e-01, 1.67509e-01, 2.98148e-01, -2.56736e+00, 9.55383e+00, -2.30901e+01, 3.34811e+01, -2.62858e+01, 8.5912e+00),
    4: (456.8, -1.28374e-01, 5.47221e-01, -3.71933e-01, -1.10286e+00, 5.88407e+00, -1.57729e+01, 2.50083e+01, -2.12146e+01, 7.40231e+00),
    5: (-8.29098, -3.23051e-02, 2.94862e-01, 1.01963e+00, -7.78714e+00, 2.72946e+01, -5.89829e+01, 7.93057e+01, -6.00696e+01, 1.96364e+01),
    6: (-61.7086, -2.36855e-01, 2.04774e-01, -1.86084e+00, 8.88411e+00, -2.6728e+01, 4.96246e+01, -5.56738e+01, 3.48015e+01, -9.26334e+00),
    7: (-20.2394, -1.9607e-01, 3.2725e-02, -1.63341e-01, 8.05985e-01, -2.41623e+00, 4.19023e+00, -4.16823e+00, 2.26433e+00, -5.12134e-01),
    8: (40.872, 2.80049e-02, -1.88535e-01, 3.76277e-01, -4.14815e-01, 2.70891e-01, -9.4272e-02, 9.52395e-03, 3.11916e-03, -6.57935e-04),
    9: (-1.57635, -5.85958e-02, 8.32983e-02, -1.04308e-01, 1.03673e-01, -2.02432e-02, -2.66387e-02, 1.75869e-02, -4.13327e-03, 3.51439e-04),
    10: (-52.5328, -5.54069e-01, 4.83742e-01, -2.7418e-01, 1.24903e-01, -4.61543e-02, 1.30508e-02, -2.56844e-03, 3.0415e-04, -1.60084e-05),
    11: (-6.04136, -2.46094e-01, 2.0544e-01, -1.19001e-01, 4.77921e-02, -1.33331e-02, 2.52723e-03, -3.12101e-04, 2.28569e-05, -7.57459e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
