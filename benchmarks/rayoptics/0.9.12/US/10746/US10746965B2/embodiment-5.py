"""US10746965B2/embodiment-5: miniature camera lens, 6 elements, 3.49 mm, f/2.26. RayOptics 0.9.12.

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
EPD = 3.49 / 2.26
HALF_FIELD = 40.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.213, None),  # 1: stop
    (1.26, 0.517, (1.54392, 55.9)),
    (8.409, 0.086, None),
    (-3.343, 0.2, (1.6612, 20.3)),
    (-251.63, 0.075, None),  # 5
    (1.543, 0.21, (1.615, 25.9)),
    (1.719, 0.409, None),
    (-2.821, 0.601, (1.54392, 55.9)),
    (-1.558, 0.56, None),
    (2.387, 0.33, (1.53463, 56.3)),  # 10
    (0.956, 0.19, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.07, (1.60176, 30.7)),
    (-11.972, 0.481, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    2: (0.0, 8.4746e-03, -2.033e-01, 1.5375e+00, -6.8302e+00, 1.7596e+01, -2.6738e+01, 2.2068e+01, -7.8312e+00, 0.0, 0.0),
    3: (0.0, 3.5044e-02, -4.6164e-01, 2.6396e+00, -1.022e+01, 2.2845e+01, -3.0444e+01, 2.2175e+01, -6.8895e+00, 0.0, 0.0),
    4: (0.0, 3.41e-02, 1.8977e-02, 1.8417e+00, -6.6189e+00, 1.1921e+01, -1.1131e+01, 4.6881e+00, -4.1317e-01, 0.0, 0.0),
    5: (0.0, 2.4025e-02, -1.3538e-01, 1.9433e+00, -6.6895e+00, 1.6218e+01, -2.4689e+01, 2.1898e+01, -8.3622e+00, 0.0, 0.0),
    6: (0.0, -2.2701e-02, -1.1112e-01, -2.0465e+00, 8.3744e+00, -1.7165e+01, 1.2745e+01, 2.3712e+01, -7.2325e+01, 7.5203e+01, -2.9392e+01),
    7: (0.0, 1.8745e-02, -4.6789e-01, 1.587e+00, -2.3549e+00, -8.8945e+00, 4.8039e+01, -9.9959e+01, 1.1115e+02, -6.4731e+01, 1.5459e+01),
    8: (0.0, -3.3078e-03, -1.1271e-01, 1.1595e+00, -7.3898e+00, 2.7121e+01, -6.0811e+01, 8.5242e+01, -7.3255e+01, 3.5675e+01, -7.6438e+00),
    9: (0.0, -4.7846e-02, 4.3506e-02, -2.9213e-01, 2.4791e+00, -9.7081e+00, 2.1833e+01, -2.9438e+01, 2.3507e+01, -1.0156e+01, 1.814e+00),
    10: (0.0, 2.5657e-01, -2.596e+00, 4.7993e+00, -5.1648e+00, 3.4632e+00, -1.3664e+00, 2.845e-01, -2.3766e-02, 0.0, 0.0),
    11: (-12.305, 7.1156e-02, -1.3016e-01, -7.5693e-01, 1.8017e+00, -1.8346e+00, 1.0069e+00, -2.9062e-01, 3.4566e-02, 0.0, 0.0),
    14: (0.0, 1.5563e-01, -9.4699e-02, -1.6746e-01, 3.3393e-01, -2.5174e-01, 9.7286e-02, -1.9037e-03, 1.4889e-03, 1.9654e-07, 7.9518e-08),
}  # fmt: skip

ELEMENTS = {6: 13}  # number: front surface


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
