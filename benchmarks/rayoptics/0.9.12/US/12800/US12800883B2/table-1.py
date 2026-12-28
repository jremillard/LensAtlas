"""US12800883B2/table-1: wide-angle lens, 7 elements, 4.305 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 4.305 / 2.04
HALF_FIELD = 69.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -4.408, None),  # 1: stop
    (40.0, 0.7, (1.5891, 61.25)),
    (2.718, 1.971, None),
    (-8.012, 1.003, (1.81, 41)),
    (-55.631, 0.634, None),  # 5
    (10.737, 1.517, (1.7725, 49.61)),
    (-8.392, 0.48, None),
    (28.93, 1.45, (1.5891, 61.25)),
    (-9.045, 0.08, None),
    (6.796, 2.806, (1.5928, 68.35)),  # 10
    (-3.639, 0.0, None),
    (-3.639, 0.5, (1.7847, 25.72)),
    (29.397, 1.486, None),
    (-181.63, 2.373, (1.5891, 61.16)),
    (-18.596, 0.055, None),  # 15
    (0.0, 0.7, (1.5168, 64.21)),
    (0.0, 2.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    4: (-1.1731, -1.0015e-02, -9.1127e-04, 1.4537e-03, -1.1263e-03, 5.3196e-04, -1.5055e-04, 2.378e-05, -1.7757e-06, 3.7314e-08, 0.0),
    5: (0.78331, -6.1139e-03, -8.3667e-04, 1.8657e-03, -1.4834e-03, 7.1218e-04, -2.0774e-04, 3.5556e-05, -3.2405e-06, 1.1954e-07, 0.0),
    14: (295.72, -8.5815e-03, 4.2307e-04, -4.2805e-04, 1.5973e-04, -3.5852e-05, 4.7089e-06, -3.4922e-07, 1.3588e-08, -2.0815e-10, 0.0),
    15: (7.5303, -5.1172e-03, 2.2229e-04, -1.7534e-04, 7.3433e-05, -1.7955e-05, 2.7517e-06, -2.6737e-07, 1.5989e-08, -5.3614e-10, 7.7115e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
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
