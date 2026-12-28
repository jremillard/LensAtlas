"""US10310232B2/embodiment-1: miniature camera lens, 7 elements, 4.075 mm, f/1.78. RayOptics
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
EPD = 4.075 / 1.78
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.354, None),  # 1: stop
    (2.002, 0.583, (1.5441, 56.12)),
    (7.228, 0.042, None),
    (4.338, 0.365, (1.651, 21.51)),
    (3.146, 0.556, None),  # 5
    (-4.949, 0.214, (1.6422, 22.41)),
    (-8.623, 0.046, None),
    (7.229, 0.462, (1.5441, 56.12)),
    (56.286, 0.473, None),
    (-19.157, 0.741, (1.7067, 56.12)),  # 10
    (-1.447, 0.033, None),
    (-4.78, 0.466, (1.7149, 29.91)),
    (-18.178, 0.356, None),
    (-2.988, 0.3, (1.5352, 56.12)),
    (2.527, 0.5, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.26, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1246, 1.0288e-02, 7.4202e-03, -2.201e-03, 8.7536e-04, 1.6808e-03, 7.1866e-04, -6.8821e-04),
    3: (-100.0, -3.9465e-03, -1.2125e-03, 5.8488e-03, 6.356e-04, -3.8103e-03, -1.2039e-03, 1.5659e-03),
    4: (-23.737, -2.3841e-02, -2.0525e-03, 3.2756e-03, -4.5484e-03, 7.1821e-04, -2.6632e-05, 9.6229e-04),
    5: (-3.9242, -5.3601e-03, -8.2092e-03, 1.6058e-03, -2.2598e-03, -1.8197e-03, -1.4605e-03, 3.7215e-03),
    6: (16.709, -6.3637e-03, -4.461e-02, -2.5218e-02, -2.6911e-04, 3.6149e-03, -4.7785e-03, 4.0337e-03),
    7: (22.91, -7.0398e-03, -3.5434e-02, -5.7821e-03, 4.5853e-03, 3.5537e-03, 8.9469e-04, -1.3666e-03),
    8: (7.4299, -6.293e-02, 1.1213e-02, 3.2797e-03, -4.08e-04, -2.2229e-04, 8.618e-05, 4.5126e-05),
    9: (97.572, -6.4248e-02, 2.2075e-03, -4.7644e-04, -1.1259e-03, -2.1774e-04, 2.0657e-04, 1.624e-04),
    10: (-100.0, -3.1242e-02, 2.3638e-03, 1.5732e-03, -1.2713e-03, -1.3489e-04, 3.5312e-05, 1.1002e-05),
    11: (-3.6526, -5.0443e-02, 1.6877e-02, -5.7591e-04, -2.0496e-04, -3.7557e-05, 5.9129e-06, -2.2174e-06),
    12: (1.8514, -8.8347e-03, 3.0697e-04, 9.2228e-05, 9.434e-06, 3.5118e-06, 9.8198e-07, 8.8307e-08),
    13: (7.6087, -1.1926e-02, 2.6065e-04, 4.5093e-05, 2.8944e-06, -9.7456e-07, -2.5721e-08, 7.6035e-08),
    14: (-0.20767, 3.4581e-03, 2.7024e-03, 2.3593e-05, -1.536e-05, -9.4474e-07, 1.0278e-08, 1.2876e-08),
    15: (-15.473, -2.2735e-02, 3.6687e-03, -4.5003e-04, 2.0348e-05, 8.0817e-07, -1.0693e-08, -6.917e-09),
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
