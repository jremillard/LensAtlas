"""US10422980B2/embodiment-1: miniature camera lens, 7 elements, 3.863 mm, f/2.15. RayOptics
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
EPD = 3.863 / 2.15
HALF_FIELD = 37.515

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.07, None),  # 1: stop
    (1.816, 0.245, (1.6509, 21.52)),
    (1.282, 0.103, None),
    (1.97, 0.437, (1.5352, 56.09)),
    (13.264, 0.06, None),  # 5
    (5.539, 0.431, (1.713, 53.94)),
    (41.212, 0.567, None),
    (5.057, 0.348, (1.6509, 21.52)),
    (3.991, 0.516, None),
    (-4.163, 0.6, (1.5352, 56.09)),  # 10
    (-0.942, 0.03, None),
    (16.238, 0.352, (1.5352, 56.09)),
    (1.953, 0.03, None),
    (1.502, 0.265, (1.8211, 24.06)),
    (0.955, 0.656, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.6198, -5.2535e-02, 2.6847e-02, -5.0916e-03, -4.1727e-02, 4.3784e-02, -9.7889e-03, 2.4772e-04),
    3: (-4.1987, -9.2813e-03, -1.5645e-02, 5.0225e-03, -2.0802e-03, -1.6448e-02, 1.2034e-02, 6.7308e-03),
    4: (-2.2258, -4.5663e-02, 2.548e-02, 8.8328e-03, -2.5809e-02, -1.3745e-04, 6.8388e-03, -4.1837e-03),
    5: (0.0, -4.6991e-02, 4.2342e-02, 4.1323e-03, 1.8491e-02, -9.0494e-03, -1.3566e-02, -1.1223e-03),
    6: (0.0, -3.7436e-02, 2.6585e-02, 9.1421e-03, -1.2482e-03, -9.2799e-04, 2.3442e-05, -7.6011e-04),
    7: (0.0, -5.0204e-02, 1.0053e-02, -1.2391e-02, 4.7389e-03, 1.6342e-03, 8.0897e-04, 3.3865e-04),
    8: (0.0, -1.1722e-01, 1.0833e-02, -7.4283e-03, 7.7307e-03, -3.4401e-03, 7.7519e-05, 5.7002e-04),
    9: (0.0, -9.8744e-02, 1.687e-02, -4.1019e-03, 1.0428e-03, 1.0551e-03, -3.8149e-04, -3.5794e-07),
    10: (5.9323, -6.9506e-04, 1.946e-02, -6.1242e-03, 4.4545e-04, 2.2082e-04, 8.8518e-05, -5.3432e-05),
    11: (-3.9276, -4.7781e-02, 3.6289e-02, -3.4231e-03, -4.6649e-04, -3.7661e-06, 3.2452e-05, -5.9473e-06),
    12: (0.0, -1.5599e-02, 1.4663e-03, -1.1547e-04, 2.2234e-06, -2.2154e-05, 1.3143e-05, -1.7107e-06),
    13: (-11.775, -3.5919e-03, -2.8189e-03, 2.3959e-04, 1.4219e-05, -1.0466e-05, 2.0239e-07, 4.4952e-08),
    14: (-5.9993, -2.7896e-02, 7.4429e-04, 2.7131e-04, -6.8399e-06, -1.6478e-06, -4.818e-07, 3.7426e-08),
    15: (-5.095, -3.4284e-02, 4.3499e-03, -2.8638e-04, 9.8593e-06, 1.2949e-06, -1.3798e-07, -1.2982e-08),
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
