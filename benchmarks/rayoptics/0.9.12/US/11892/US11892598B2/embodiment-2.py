"""US11892598B2/embodiment-2: miniature camera lens, 5 elements, 3.382 mm, f/2.45. RayOptics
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
EPD = 3.382 / 2.45
HALF_FIELD = 43.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.055, None),  # 1: stop
    (1.707, 0.587, (1.5444, 55.82)),
    (7.08, 0.344, None),
    (-6.802, 0.44, (1.5444, 55.82)),
    (-4.757, 0.058, None),  # 5
    (-3.455, 0.416, (1.67, 19.39)),
    (-13.332, 0.323, None),
    (2.081, 0.542, (1.5444, 55.82)),
    (25.67, 0.359, None),
    (1.604, 0.461, (1.5346, 55.69)),  # 10
    (0.88, 0.498, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.292, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-6.8634, 1.5994e-01, -2.1217e-02, -1.266e+00, 8.871e+00, -3.5445e+01, 8.668e+01, -1.2764e+02, 1.0341e+02, -3.5345e+01),
    3: (-98.94, -1.7956e-02, 1.6228e-02, -9.9807e-01, 5.0756e+00, -1.6795e+01, 3.4182e+01, -4.2087e+01, 2.8375e+01, -7.8567e+00),
    4: (37.964, -1.0634e-01, 1.6724e-02, -2.8253e-01, -3.2141e+00, 2.2538e+01, -7.0655e+01, 1.1857e+02, -1.0451e+02, 3.8336e+01),
    5: (18.852, -6.6471e-01, 6.2997e-01, 7.6596e+00, -5.4552e+01, 1.7521e+02, -3.2446e+02, 3.5418e+02, -2.117e+02, 5.3425e+01),
    6: (-1.1091, -8.7952e-01, 1.1011e+00, 6.3666e+00, -4.7263e+01, 1.484e+02, -2.6679e+02, 2.8282e+02, -1.6444e+02, 4.0405e+01),
    7: (88.561, -5.0112e-01, 8.9628e-01, -1.3265e+00, 1.2661e+00, -3.7194e-01, -5.8003e-01, 7.3964e-01, -3.4928e-01, 6.2801e-02),
    8: (-9.6344, 9.7846e-03, 3.0084e-02, -1.2155e-01, 1.4725e-01, -1.39e-01, 9.1976e-02, -3.7797e-02, 8.4811e-03, -7.822e-04),
    9: (-97.833, 8.5485e-02, 3.7798e-02, -1.267e-01, 9.3644e-02, -3.7578e-02, 9.1899e-03, -1.3615e-03, 1.1216e-04, -3.942e-06),
    10: (-6.4445, -3.109e-01, 1.5208e-01, -3.9312e-02, 6.8391e-03, -9.4889e-04, 1.1728e-04, -1.1898e-05, 7.8988e-07, -2.4112e-08),
    11: (-3.351, -1.9247e-01, 1.1494e-01, -4.898e-02, 1.3716e-02, -2.5079e-03, 3.0095e-04, -2.3279e-05, 1.0771e-06, -2.3137e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
