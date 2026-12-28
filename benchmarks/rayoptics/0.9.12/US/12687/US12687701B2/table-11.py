"""US12687701B2/table-11: wide-angle lens, 7 elements, 5.965 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 5.965 / 1.65
HALF_FIELD = 50.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -7.108, None),  # 1: stop
    (-23.367, 0.896, (1.7738, 47.17)),
    (12.886, 2.364, None),
    (-5.808, 4.563, (1.497, 81.59)),
    (-7.683, 0.493, None),  # 5
    (11.386, 3.241, (1.6131, 60.61)),
    (-18.807, 1.633, None),
    (10.027, 5.907, (1.497, 81.59)),
    (-7.0, 0.0, None),
    (-7.0, 0.162, (1.7283, 28.31)),  # 10
    (19.0, 0.124, None),
    (24.806, 2.989, (1.5831, 59.46)),
    (-5.547, 0.053, None),
    (4.802, 1.062, (1.8514, 40.07)),
    (2.929, 2.416, None),  # 15
    (0.0, 0.9, (1.5168, 64.21)),
    (0.0, 0.641, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-47.385, 7.4702e-03, -9.7146e-04, 9.0745e-05, -5.6103e-06, 2.1114e-07, -4.1976e-09, 3.1864e-11),
    3: (-20.943, 1.1135e-02, -7.9966e-04, -4.165e-05, 2.3135e-05, -2.9473e-06, 1.7777e-07, -4.0571e-09),
    12: (-80.759, 1.0367e-03, -8.5443e-05, 5.5987e-06, -1.7741e-07, 4.8118e-09, -4.906e-11, 1.1546e-12),
    13: (-4.2041, 1.7069e-03, -3.265e-05, -1.1058e-06, 3.2326e-07, -1.0667e-08, 1.6901e-10, 1.4007e-14),
    14: (-0.82112, -6.896e-03, 5.2943e-04, -3.653e-05, 1.7793e-06, -4.6268e-08, 5.5543e-10, -2.6612e-12),
    15: (-3.1519, -3.9913e-03, 4.0472e-04, -3.0534e-05, 1.476e-06, -3.7311e-08, 3.4195e-10, 2.2186e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
