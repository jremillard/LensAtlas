"""US11314061B2/embodiment-2: miniature camera lens, 7 elements, 6.775 mm, f/1.73. RayOptics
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
EPD = 6.775 / 1.73
HALF_FIELD = 40.945

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.658, None),  # 1: stop
    (2.607, 1.02, (1.545, 55.81)),
    (11.797, 0.04, None),
    (5.634, 0.24, (1.67, 19.39)),
    (3.478, 0.611, None),  # 5
    (25.086, 0.34, (1.67, 19.39)),
    (15.821, 0.324, None),
    (36.032, 0.714, (1.545, 55.81)),
    (-16.409, 0.652, None),
    (10.196, 0.4, (1.5661, 37.71)),  # 10
    (5.439, 0.298, None),
    (2.958, 0.548, (1.545, 55.81)),
    (9.949, 1.055, None),
    (-11.701, 0.569, (1.5346, 55.69)),
    (4.015, 0.305, None),  # 15
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.574, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0083033, 2.2478e-03, -1.1771e-03, -4.2008e-04, 1.9287e-03, -1.8084e-03, 8.8472e-04, -2.462e-04, 3.6814e-05, -2.2991e-06),
    3: (-8.121, -6.3809e-03, -1.8177e-03, 9.9987e-03, -9.0908e-03, 4.3401e-03, -1.2488e-03, 2.1892e-04, -2.1411e-05, 8.5777e-07),
    4: (-0.55642, -5.6785e-03, -1.3244e-02, 2.8692e-02, -2.294e-02, 1.0187e-02, -2.6743e-03, 4.1674e-04, -3.6628e-05, 1.4198e-06),
    5: (0.32671, 7.3471e-03, -2.4772e-02, 4.4181e-02, -3.7252e-02, 1.8853e-02, -5.776e-03, 1.0449e-03, -9.2196e-05, 1.6168e-06),
    6: (5.454, -1.516e-02, -3.7833e-03, 3.5792e-03, 5.5619e-03, -1.1524e-02, 8.9643e-03, -3.6026e-03, 7.5074e-04, -6.4224e-05),
    7: (-6.2521, -2.5969e-02, 2.3158e-02, -4.5487e-02, 5.707e-02, -4.4106e-02, 2.1421e-02, -6.3474e-03, 1.0534e-03, -7.5105e-05),
    8: (-10.0, -1.9255e-02, 1.6378e-02, -4.2558e-02, 5.1179e-02, -3.6788e-02, 1.6279e-02, -4.3407e-03, 6.3986e-04, -3.988e-05),
    9: (-4.5844, -4.572e-03, -2.1335e-02, 2.5769e-02, -2.2371e-02, 1.2327e-02, -4.2901e-03, 9.1343e-04, -1.0865e-04, 5.5291e-06),
    10: (-10.0, -2.6125e-02, 1.0817e-02, -5.4201e-03, 2.0991e-03, -7.1099e-04, 1.7588e-04, -2.645e-05, 2.0951e-06, -6.6541e-08),
    11: (0.029156, -5.7426e-02, 8.5753e-03, 4.2478e-03, -3.4891e-03, 1.1135e-03, -1.9272e-04, 1.8904e-05, -9.9117e-07, 2.1642e-08),
    12: (-1.0097, -8.5739e-03, -1.5101e-02, 7.9357e-03, -2.709e-03, 5.4463e-04, -6.1784e-05, 3.6386e-06, -8.3477e-08, -2.1181e-10),
    13: (-1.6281, 3.446e-02, -2.0748e-02, 5.7991e-03, -1.2568e-03, 1.9308e-04, -1.9021e-05, 1.1139e-06, -3.4527e-08, 4.2356e-10),
    14: (0.35381, -5.1752e-02, 1.0688e-02, -1.5395e-03, 2.0094e-04, -1.9541e-05, 1.2304e-06, -4.6943e-08, 9.8767e-10, -8.8062e-12),
    15: (-0.37256, -5.5942e-02, 1.2948e-02, -2.5062e-03, 3.3711e-04, -2.946e-05, 1.6211e-06, -5.4018e-08, 9.9538e-10, -7.8018e-12),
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
