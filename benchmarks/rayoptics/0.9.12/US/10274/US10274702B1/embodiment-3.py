"""US10274702B1/embodiment-3: miniature camera lens, 7 elements, 3.77 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.77 / 2.2
HALF_FIELD = 38.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.07, None),  # 1: stop
    (9.6723, 0.213, (1.6713, 19.24)),
    (6.9087, 0.029, None),
    (3.4409, 0.652, (1.883, 40.81)),
    (-8.2868, 0.03, None),  # 5
    (14.2045, 0.21, (1.6713, 19.24)),
    (3.8495, 0.643, None),
    (88.1171, 0.296, (1.9229, 20.88)),
    (9.7083, 0.14, None),
    (-4.2734, 0.975, (1.5352, 56.09)),  # 10
    (-0.945, 0.03, None),
    (-5.1364, 0.332, (1.5352, 56.09)),
    (-12.9172, 0.03, None),
    (3.9834, 0.532, (1.5352, 56.09)),
    (1.0097, 0.683, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (3.2007, -9.9467e-02, 2.6025e-02, 1.0277e-02, -9.6066e-02, 2.7123e-01, -3.1716e-01, 1.2786e-01),
    3: (41.24, -1.8693e-01, 1.4901e-01, -2.0513e-01, 4.0023e-01, -5.3974e-01, 3.3952e-01, -9.1406e-02),
    4: (-17.698, 5.9803e-03, 1.0926e-02, 6.8406e-03, -1.66e-02, -2.1491e-02, 2.3114e-02, -1.5834e-02),
    5: (-71.822, -6.619e-03, -2.2039e-01, 3.8995e-01, -3.47e-01, 2.0748e-01, -1.3665e-01, 4.9027e-02),
    6: (0.0, -4.9626e-02, -2.8398e-01, 5.6164e-01, -4.799e-01, 2.8511e-01, -2.1121e-01, 8.606e-02),
    7: (0.0, -8.0866e-02, -1.9086e-02, 6.772e-02, -8.755e-02, 6.7884e-02, -5.6645e-02, 2.1983e-02),
    8: (-99.0, -1.5328e-01, -8.6521e-03, -3.0012e-02, 2.2505e-02, 2.0946e-02, -3.2232e-02, 1.3351e-02),
    9: (8.8553, -1.2603e-01, 1.1875e-02, 2.2539e-03, 7.0614e-04, 2.4456e-03, -6.1056e-04, 2.2674e-04),
    10: (3.5523, 1.665e-02, 2.3736e-02, -7.8907e-03, -2.569e-04, 6.9958e-04, -7.2573e-05, -3.5968e-05),
    11: (-3.1136, -6.9705e-02, 3.1308e-02, -9.9801e-04, -5.1829e-04, -1.1133e-04, -1.466e-05, 5.542e-06),
    12: (-92.996, -4.1536e-02, 1.0663e-03, 3.7988e-04, -9.721e-05, 1.1109e-04, 1.5732e-05, -5.8709e-06),
    13: (34.869, -7.4812e-03, 9.5755e-04, 1.1268e-04, 2.8529e-05, 4.8499e-06, 3.7982e-07, 1.182e-07),
    14: (-99.173, 1.0751e-03, -9.0289e-04, 2.3344e-05, 1.4177e-05, 1.3898e-06, 6.6227e-08, -4.3348e-08),
    15: (-6.5354, -2.0584e-02, 3.3468e-03, -3.1408e-04, -6.7362e-07, 1.0443e-06, 1.7313e-07, -1.8122e-08),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
