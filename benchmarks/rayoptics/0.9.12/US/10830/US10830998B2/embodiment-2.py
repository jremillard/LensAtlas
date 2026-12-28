"""US10830998B2/embodiment-2: miniature camera lens, 5 elements, 3.59 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.59 / 2.25
HALF_FIELD = 38.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.909, 0.64, (1.5439, 56)),
    (-17.178, 0.096, None),
    (-1234.885, 0.433, (1.6613, 20.4)),
    (3.8, 0.555, None),  # 5
    (-32.592, 1.128, (1.5439, 56)),
    (-1.277, 0.271, None),
    (24.878, 0.337, (1.5346, 56.2)),
    (2.199, 0.327, None),
    (0.0, 0.26, (1.5768, 31.5)),  # 10
    (2.36, 0.684, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    2: (-0.16909, 2.4582e-03, -1.9902e-03, 3.5655e-03, -2.9114e-03, -3.5539e-03, -1.5689e-03, -2.8497e-04, 5.0797e-04, -1.7694e-03, -2.2005e-03, -1.4489e-03, -4.2926e-04, -4.3161e-05, 7.4864e-04, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 4.7045e-04, -4.7866e-05, -1.3673e-03, -4.2272e-03, -3.1861e-03, -2.3986e-03, -7.4816e-04, -1.8956e-03, -7.8294e-04, -8.0358e-04, 5.4767e-04, -6.1838e-04, -4.4931e-04, -7.5199e-04, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 5.9142e-03, -1.0984e-02, -1.138e-02, 5.3527e-03, 6.3483e-03, 2.3215e-03, 9.3307e-04, 7.1041e-04, 5.5292e-04, 2.0838e-05, -4.7883e-04, 3.1267e-04, -1.9151e-04, 1.3373e-04, -2.6115e-05, -2.1483e-04, -2.3542e-04, -1.0728e-04),
    5: (0.03327, 5.2157e-03, 9.0751e-03, 4.5951e-03, 3.7812e-03, 8.7836e-04, 1.0141e-03, 1.074e-03, 1.9127e-03, 1.2776e-03, 1.3078e-03, 6.7691e-04, 2.268e-04, 1.2835e-04, 5.9109e-05, 5.0274e-05, -1.2512e-04, -2.864e-04, -2.3064e-04),
    6: (0.0, -1.3461e-03, 1.0079e-02, -1.3413e-02, -1.2548e-02, 2.7495e-02, -6.343e-03, -6.8312e-03, -6.2626e-04, -2.745e-04, -2.0831e-04, 7.4088e-04, 6.8243e-04, 5.4046e-05, -1.1874e-05, 1.2161e-05, -4.6237e-05, -8.7838e-05, 1.391e-05),
    7: (-4.184, -2.0723e-02, -8.0097e-03, -8.2608e-03, -7.844e-04, 2.7268e-03, 1.7983e-03, 2.0885e-04, 1.1942e-04, -5.3544e-06, -1.5098e-04, 1.7578e-05, 3.7472e-06, -8.2175e-06, -3.4846e-06, -5.4879e-07, 2.1217e-06, 9.3529e-07, 1.503e-07),
    8: (0.0, -2.5126e-02, 4.9559e-02, -6.0616e-02, -8.9624e-02, 1.6237e-01, -1.564e-01, 9.633e-02, -2.0394e-02, -1.1113e-03, -1.0269e-02, 6.7703e-03, 3.7073e-03, -4.3302e-03, 1.0537e-03, -7.6074e-07, 2.1807e-06, -7.4429e-07, -1.6898e-06),
    9: (-5.8712, 5.5964e-03, -4.456e-02, -1.0753e-02, 1.4661e-02, -7.0281e-05, -1.683e-03, 3.7484e-05, 2.9573e-04, -9.0236e-05, -2.0476e-05, 2.2436e-06, -1.7081e-06, 2.5324e-06, -4.6543e-07, 1.0967e-07, -1.1638e-07, 5.0613e-08, -3.6105e-09),
    11: (-16.426, 4.185e-04, -8.5726e-03, -1.3588e-04, 5.9024e-05, 4.582e-05, 1.1706e-05, 1.1585e-06, 5.7919e-08, 5.7664e-08, -5.3798e-08, -8.4409e-10, -9.8245e-09, 4.8365e-09, -1.5859e-09, -2.7325e-10, -1.8294e-10, -9.2526e-11, -4.4117e-11),
}  # fmt: skip

ELEMENTS = {5: 10}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
