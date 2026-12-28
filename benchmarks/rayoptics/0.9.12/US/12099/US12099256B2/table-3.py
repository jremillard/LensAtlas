"""US12099256B2/table-3: wide-angle lens, 7 elements, 3.43 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 450.509
STOP = 1
EPD = 3.43 / 1.85
HALF_FIELD = 46.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.209, None),  # 1: stop
    (1.897, 0.457, (1.544, 56.114)),
    (7.207, 0.149, None),
    (-20.203, 0.357, (1.535, 55.66)),
    (-4.257, 0.096, None),  # 5
    (-4.607, 0.222, (1.655, 21.51)),
    (-8.335, 0.187, None),
    (-16.021, 0.285, (1.67, 20.51)),
    (20.989, 0.188, None),
    (-5.043, 0.735, (1.567, 37.72)),  # 10
    (-1.258, 0.083, None),
    (-5.528, 0.318, (1.671, 20.67)),
    (10.005, 0.328, None),
    (1.191, 0.414, (1.534, 55.77)),
    (0.836, 0.493, None),  # 15
    (0.0, 0.237, (1.517, 64.167)),
    (0.0, 0.377, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.53689, 6.3921e-04, -1.6885e-01, 1.5894e+00, -7.7578e+00, 2.1347e+01, -3.5081e+01, 3.4068e+01, -1.8076e+01, 4.0442e+00),
    3: (20.878, -1.0081e-02, -4.1839e-01, 2.4711e+00, -8.94e+00, 1.9732e+01, -2.7111e+01, 2.257e+01, -1.0389e+01, 2.0338e+00),
    4: (96.293, -3.8496e-02, -1.5909e-01, 1.0358e+00, -3.6048e+00, 7.2464e+00, -8.2539e+00, 4.8328e+00, -9.3008e-01, -1.5362e-01),
    5: (3.0802, -5.1517e-02, -1.3782e-02, 5.6641e-02, 1.2766e-01, -1.0705e+00, 2.5463e+00, -2.9744e+00, 1.725e+00, -3.9554e-01),
    6: (0.50424, 2.1258e-02, -3.3378e-01, 2.377e+00, -9.8492e+00, 2.5235e+01, -4.0402e+01, 3.9292e+01, -2.122e+01, 4.8816e+00),
    7: (-0.034866, 3.747e-03, -6.5919e-02, 3.5709e-01, -9.3915e-01, 1.3488e+00, -9.8681e-01, 1.739e-01, 2.0198e-01, -9.3593e-02),
    8: (89.688, -1.1109e-01, -2.3479e-01, 8.7223e-01, -2.0383e+00, 2.5648e+00, -1.3458e+00, -4.2193e-01, 8.2208e-01, -2.699e-01),
    9: (-98.711, -1.0277e-01, -4.3106e-02, 3.0673e-01, -5.9403e-01, 6.4311e-01, -4.5154e-01, 2.132e-01, -6.4216e-02, 9.7438e-03),
    10: (8.7938, -1.0609e-01, -7.8549e-02, 8.8727e-01, -1.8811e+00, 2.2557e+00, -1.7375e+00, 8.4977e-01, -2.4033e-01, 2.9917e-02),
    11: (-3.0442, -1.0855e-01, 1.1087e-01, -4.5295e-02, -2.8468e-02, 2.073e-02, 2.0825e-02, -2.4776e-02, 9.0203e-03, -1.1503e-03),
    12: (-99.0, 2.0087e-01, -1.1837e-01, -1.7145e-02, 5.0844e-02, -3.1143e-02, 1.0897e-02, -2.3405e-03, 2.8554e-04, -1.5058e-05),
    13: (13.068, 2.0344e-01, -1.8946e-01, 8.5058e-02, -2.3649e-02, 3.8317e-03, -2.4445e-04, -2.1733e-05, 4.5869e-06, -2.1861e-07),
    14: (-7.7362, -3.0309e-02, -8.4216e-02, 7.7109e-02, -3.6395e-02, 1.0439e-02, -1.8343e-03, 1.9207e-04, -1.1002e-05, 2.6548e-07),
    15: (-3.8444, -5.8699e-02, -1.3442e-02, 2.3117e-02, -1.2158e-02, 3.5186e-03, -6.0175e-04, 6.0373e-05, -3.2839e-06, 7.4756e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
