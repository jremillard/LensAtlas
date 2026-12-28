"""US9442275B2/embodiment-2: miniature camera lens, 6 elements, 4.572 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 4.572 / 1.6
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08107, None),  # 1: stop
    (3.49938, 0.444378, (1.565, 58)),
    (4.75712, 0.167707, None),
    (2.62366, 0.382492, (1.565, 58)),
    (4.38977, 0.744853, None),  # 5
    (-2.56449, 0.2, (1.65, 21.4)),
    (-7.15818, 0.108759, None),
    (5.47393, 2.036524, (1.565, 58)),
    (-5.48949, 0.552125, None),
    (4.90133, 0.6, (1.565, 58)),  # 10
    (-2.2449, 0.386979, None),
    (-6.44523, 0.328736, (1.565, 54.5)),
    (1.58495, 0.8, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.382555, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.113506, 2.48482e-02, 1.78583e-03, -2.12172e-03, 9.8885e-04, 0.0, 0.0),
    3: (-47.615752, -1.35223e-02, 1.01746e-02, -4.10422e-03, 1.29268e-03, 0.0, 0.0),
    4: (-10.080163, -2.71561e-02, -1.05799e-02, 1.70679e-03, 1.05359e-04, 0.0, 0.0),
    5: (-1.779355, -4.09948e-02, -1.42668e-02, 3.13075e-03, -1.8998e-04, 0.0, 0.0),
    6: (1.374078, 2.91825e-02, -1.141e-02, 3.95588e-04, 6.91389e-04, 0.0, 0.0),
    7: (4.19442, 4.10708e-03, 8.47317e-04, -3.69577e-04, -8.1186e-05, 0.0, 0.0),
    8: (-48.781708, -1.59373e-03, -8.58368e-04, 1.14046e-04, -6.0951e-05, 0.0, 0.0),
    9: (2.437829, -2.39937e-02, 1.51221e-03, 2.33463e-04, -4.26985e-05, 0.0, 0.0),
    10: (-4.851063, -2.03035e-02, -1.1807e-03, 7.9282e-05, 4.69609e-06, -1.5214e-06, -1.92662e-07),
    11: (-9.407283, 4.67311e-03, -4.89093e-04, -5.23374e-05, -3.6365e-06, 1.19431e-07, 9.81245e-08),
    12: (0.267119, 8.91534e-04, 4.43036e-04, -4.88599e-06, -1.03781e-06, -2.60696e-09, -5.74474e-09),
    13: (-5.024131, -7.74943e-03, 3.20348e-04, 5.86142e-06, -1.87555e-06, -2.20388e-08, 2.00387e-09),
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
