"""US9411131B2/embodiment-3: miniature camera lens, 6 elements, 3.41 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.41 / 1.8
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.97426, 0.496431, (1.565, 58)),  # 1
    (-6.15514, 0.05, None),
    (0.0, 0.002361, None),  # 3: stop
    (2.04468, 0.324758, (1.565, 54.5)),
    (1.93884, 0.615634, None),  # 5
    (-3.22426, 0.3, (1.607, 26.6)),
    (6.42088, 0.05, None),
    (4.5411, 1.1937, (1.565, 58)),
    (-10.4719, 0.162917, None),
    (-12.8231, 0.724083, (1.565, 58)),  # 10
    (-1.13294, 0.05, None),
    (2.69118, 0.688028, (1.565, 54.5)),
    (0.92239, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.534576, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (17.21715, 9.49691e-04, -1.2844e-02, -4.01831e-03, 1.43968e-03, 0.0, 0.0),
    2: (-1.163963, 1.99939e-02, -8.34662e-03, -8.73713e-03, 7.21924e-03, 0.0, 0.0),
    4: (-6.508204, 1.55525e-02, 1.98405e-03, -1.60859e-02, 1.65413e-02, 0.0, 0.0),
    5: (-7.148286, -2.75884e-02, -3.71821e-02, 1.87766e-03, -6.39579e-03, 0.0, 0.0),
    6: (3.84376, -5.25772e-02, -7.7788e-02, 1.98523e-02, -3.59274e-02, 0.0, 0.0),
    7: (-33.691666, -4.31395e-03, -1.03052e-02, 2.44174e-03, 3.47042e-05, 0.0, 0.0),
    8: (-34.864589, 8.70535e-03, 4.28171e-03, -1.90627e-03, 1.30895e-04, 7.70838e-04, -1.91247e-04),
    9: (28.303501, -3.66696e-02, -3.23338e-03, 7.22243e-05, 1.2796e-04, -3.36043e-05, 2.20027e-05),
    10: (25.617079, -2.78838e-03, 3.07224e-03, -2.75941e-03, -6.73084e-04, 0.0, 0.0),
    11: (-2.655519, -1.61932e-02, 7.05722e-03, 7.14135e-04, -2.92983e-04, -8.16052e-05, 4.33474e-06),
    12: (-20.157262, -2.38904e-02, -6.09639e-03, 1.75471e-03, 2.59934e-04, 2.78226e-05, -2.84058e-06),
    13: (-3.95828, -4.40998e-02, 1.05125e-02, -2.40215e-03, 1.21236e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
