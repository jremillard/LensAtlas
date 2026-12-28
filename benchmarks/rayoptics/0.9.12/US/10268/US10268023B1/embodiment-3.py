"""US10268023B1/embodiment-3: miniature camera lens, 7 elements, 3.941 mm, f/2.15. RayOptics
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
EPD = 3.941 / 2.15
HALF_FIELD = 37.305

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (1.57, 0.21, (1.8211, 24.06)),
    (1.271, 0.102, None),
    (2.077, 0.456, (1.713, 53.94)),
    (26.469, 0.05, None),  # 5
    (58.775, 0.484, (1.5346, 56.07)),
    (-15.706, 0.449, None),
    (-3.461, 0.334, (1.6713, 19.24)),
    (-25.31, 0.097, None),
    (-49.391, 1.325, (1.5346, 56.07)),  # 10
    (-1.003, 0.05, None),
    (15.945, 0.276, (1.5346, 56.07)),
    (6.558, 0.05, None),
    (2.616, 0.252, (1.5352, 56.12)),
    (0.789, 0.704, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.6171, -3.7793e-02, 3.1319e-02, -1.7881e-02, -2.742e-02, 3.8299e-02, -2.2493e-02, 4.0523e-03),
    3: (-4.099, -2.0556e-02, -8.7998e-03, 3.8446e-03, -1.4385e-02, -6.1119e-03, 1.627e-02, -6.7835e-03),
    4: (-1.2615, -6.1377e-02, 3.4731e-02, -1.8873e-02, -1.2342e-03, 2.6215e-03, -3.0851e-04, -7.2127e-04),
    5: (58.242, -4.7818e-03, 1.3019e-02, -3.1738e-03, 1.6922e-03, -5.9142e-03, 1.9126e-03, -4.5278e-04),
    6: (0.0, 1.9084e-02, 5.4347e-03, 9.2227e-03, 2.1792e-03, 2.8425e-04, 1.7155e-04, -1.4101e-05),
    7: (64.666, -2.6519e-02, -1.2747e-02, -2.495e-03, 3.4646e-03, 5.1688e-04, 4.3554e-04, 2.3799e-04),
    8: (0.26607, -1.2637e-01, -5.3788e-03, -1.406e-02, 1.3175e-02, 1.0327e-04, -5.8206e-04, -6.198e-04),
    9: (-27.704, -1.077e-01, 2.2589e-02, -8.7248e-03, 1.6044e-02, -1.6468e-02, 7.2163e-03, -6.1218e-04),
    10: (0.0, -3.2135e-02, 7.5105e-03, -3.2368e-03, 7.8817e-04, -1.4833e-03, -8.3789e-04, 5.4326e-04),
    11: (-4.6263, -4.9351e-02, 2.9015e-02, -3.4561e-03, -4.7291e-04, 1.1352e-05, -1.2318e-06, -1.3127e-08),
    12: (0.0052923, -2.0041e-02, 5.4733e-03, -7.1588e-04, -6.8898e-05, -7.7279e-07, 2.6319e-07, -1.7648e-10),
    13: (1.2366, -1.5567e-02, -4.4253e-03, 3.6764e-04, 4.76e-05, -6.7114e-07, -2.8036e-07, -6.2532e-08),
    14: (-9.4281, -5.1504e-02, 2.7411e-03, 5.9195e-04, 6.7529e-05, -5.6625e-06, -6.8307e-07, -2.8269e-07),
    15: (-4.0743, -4.3645e-02, 7.1337e-03, -3.5006e-04, -1.6311e-05, 1.6478e-06, -1.2972e-08, -1.0826e-08),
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
