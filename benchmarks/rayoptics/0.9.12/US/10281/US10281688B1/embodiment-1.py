"""US10281688B1/embodiment-1: miniature camera lens, 7 elements, 3.886 mm, f/2.15. RayOptics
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
EPD = 3.886 / 2.15
HALF_FIELD = 37.33

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.917, 0.245, (1.6509, 21.52)),
    (1.338, 0.107, None),
    (2.08, 0.437, (1.5352, 56.09)),
    (24.226, 0.06, None),  # 5
    (5.002, 0.455, (1.5352, 56.09)),
    (25.54, 0.518, None),
    (5.172, 0.277, (1.9229, 20.88)),
    (4.698, 0.638, None),
    (-4.287, 0.59, (1.5352, 56.09)),  # 10
    (-0.917, 0.035, None),
    (17.603, 0.388, (1.5352, 56.09)),
    (1.878, 0.04, None),
    (1.606, 0.26, (1.8211, 24.06)),
    (0.989, 0.69, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.7841, -4.8186e-02, 2.8141e-02, -8.8242e-03, -4.0519e-02, 4.2603e-02, -6.5363e-03, -1.811e-03),
    3: (-4.2422, -5.7414e-03, -9.4047e-03, -1.1198e-05, -8.6682e-03, -1.3327e-02, 1.3182e-02, 1.6088e-03),
    4: (-2.2284, -5.0246e-02, 2.3324e-02, 4.1762e-03, -1.911e-02, -3.6003e-03, 2.7724e-03, -4.6418e-03),
    5: (-185.2, -4.7445e-02, 3.8606e-02, -7.921e-03, 1.9379e-02, -4.1401e-03, -1.2138e-02, -1.413e-03),
    6: (-0.5528, -2.7866e-02, 2.6722e-02, 7.8344e-03, -4.3544e-03, -1.0576e-03, 6.4263e-04, -5.118e-04),
    7: (62.925, -5.0025e-02, 8.204e-03, -1.1229e-02, 4.1567e-03, 1.9499e-03, 3.5552e-04, 1.4204e-04),
    8: (-0.20576, -1.1315e-01, 9.827e-03, -7.7712e-03, 1.1095e-02, -1.6326e-03, -1.1758e-04, -1.7901e-06),
    9: (0.038637, -1.0331e-01, 1.4797e-02, -3.013e-03, 2.0911e-03, 1.3385e-03, -4.6922e-04, -2.5533e-05),
    10: (6.1391, -7.1617e-03, 1.9851e-02, -5.746e-03, 4.2132e-04, 5.823e-05, 9.8584e-05, -1.1187e-05),
    11: (-3.6735, -5.6374e-02, 3.5554e-02, -2.987e-03, -3.3844e-04, 2.4625e-05, 3.469e-05, -1.7386e-06),
    12: (0.0, -2.1005e-02, 1.9384e-03, -1.3897e-04, -1.6261e-05, -1.9479e-05, 1.3667e-05, -1.732e-06),
    13: (-11.836, -4.1697e-03, -3.2423e-03, 1.7294e-04, 1.3592e-05, -7.7888e-06, 2.603e-07, 1.6922e-08),
    14: (-6.1178, -2.9379e-02, 4.8968e-04, 2.9371e-04, -4.6052e-06, -1.5534e-06, -3.4891e-07, 2.3433e-08),
    15: (-4.9584, -3.6207e-02, 4.7166e-03, -2.7681e-04, 6.6641e-06, 8.9909e-07, -1.7226e-07, -1.773e-09),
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
