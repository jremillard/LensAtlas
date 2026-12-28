"""US11543629B2/example-7: wide-angle lens, 5 elements, 0.89 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 700.0
STOP = 3
EPD = 0.89 / 2.27
HALF_FIELD = 64.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-13.4476, 0.2614, (1.55, 56.1)),  # 1
    (1.1288, 0.6057, None),
    (0.0, -0.0155, None),  # 3: stop
    (1.209, 0.3824, (1.55, 56.1)),
    (-0.8927, 0.0816, None),  # 5
    (-5.924, 0.2684, (1.68, 19.3)),
    (2.287, 0.0677, None),
    (8.3477, 0.4657, (1.55, 56.1)),
    (-1.2732, 0.0613, None),
    (0.6956, 0.294, (1.67, 20.4)),  # 10
    (0.6452, 0.277, None),
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.1219, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (98.779, 1.4014e+00, -3.7904e+00, 6.3292e+00, 8.9986e-01, -2.8086e+01, 6.0351e+01, -6.3169e+01, 3.3935e+01, -7.4797e+00),
    2: (3.4131, 4.1917e+00, -5.941e+01, 7.1479e+02, -4.8704e+03, 1.8315e+04, -3.4637e+04, 2.543e+04, 0.0, 0.0),
    4: (-7.9126, 2.68e-01, -1.7154e+01, 3.1943e+02, -2.161e+03, -7.746e+04, 1.8533e+06, -1.7859e+07, 8.4845e+07, -1.6233e+08),
    5: (3.639, -9.0939e-01, -9.457e+00, 2.3286e+02, -1.9051e+03, 7.6256e+03, -1.5421e+04, 1.2536e+04, 0.0, 0.0),
    6: (93.706, -1.8329e+00, -2.4981e+01, 7.5781e+02, -1.105e+04, 9.8139e+04, -5.5105e+05, 1.8829e+06, -3.5372e+06, 2.7856e+06),
    7: (-6.7534, -7.0485e-01, -7.8713e+00, 1.0652e+02, -5.9625e+02, 1.8157e+03, -2.9436e+03, 1.8054e+03, 1.0663e+03, -1.5059e+03),
    8: (12.3331, 3.921e-01, -9.4429e+00, 7.5901e+01, -3.141e+02, 7.251e+02, -9.3087e+02, 5.6196e+02, -2.2233e+01, -9.2887e+01),
    9: (-0.0687, -4.1243e+00, 4.88e+01, -3.2556e+02, 1.3607e+03, -3.5615e+03, 5.7906e+03, -5.6378e+03, 2.9914e+03, -6.611e+02),
    10: (-0.804, -3.9312e+00, 2.8477e+01, -1.6536e+02, 6.0395e+02, -1.4318e+03, 2.218e+03, -2.173e+03, 1.2164e+03, -2.9423e+02),
    11: (-2.1544, -1.4272e-01, -2.0408e+00, 6.3678e+00, -9.8879e+00, 9.3024e+00, -5.5139e+00, 2.0132e+00, -4.1317e-01, 3.6388e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
