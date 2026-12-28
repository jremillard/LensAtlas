"""US11796769B2/embodiment-2: miniature camera lens, 5 elements, 5.36 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 5.36 / 2.2
HALF_FIELD = 31.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.28, None),  # 1: stop
    (2.095, 1.15, (1.5444, 55.82)),
    (-4.488, 0.104, None),
    (-4.185, 0.348, (1.661, 20.53)),
    (6.66, 0.442, None),  # 5
    (13.11, 0.383, (1.661, 20.53)),
    (-80.359, 0.15, None),
    (-2.732, 0.545, (1.5444, 55.82)),
    (-2.151, 1.039, None),
    (12.86, 0.688, (1.5236, 55.69)),  # 10
    (2.047, 0.492, None),
    (0.0, 0.276, (1.5168, 64.17)),
    (0.0, 0.384, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.0075971, -8.4213e-03, -3.59e-03, -3.3073e-03, 1.4888e-03, -2.0093e-03, 4.8446e-04, -4.2991e-05, 0.0),
    3: (-10.138, 4.1878e-02, -5.7645e-02, 4.0791e-02, -4.1031e-02, 3.0016e-02, -1.114e-02, 1.5665e-03, 0.0),
    4: (-21.6, 1.0057e-01, -8.9013e-02, 9.5853e-02, -9.6181e-02, 7.0854e-02, -2.6724e-02, 4.0213e-03, 0.0),
    5: (28.729, 5.475e-02, -2.8093e-02, 1.272e-02, -4.4447e-03, 9.7655e-04, -1.1288e-04, 5.1763e-06, 0.0),
    6: (0.15999, -1.1482e-01, 7.1959e-04, 1.6473e-02, -1.196e-01, 1.4003e-01, -8.1049e-02, 2.0959e-02, 0.0),
    7: (90.0, -1.331e-01, 3.1734e-02, 5.3641e-02, -1.4623e-01, 1.5692e-01, -9.1396e-02, 2.8607e-02, -3.5185e-03),
    8: (-21.116, -1.9994e-01, 2.1539e-01, -8.6325e-02, 2.0437e-02, -6.934e-03, 2.5561e-03, -3.7936e-04, 0.0),
    9: (-1.1082, -2.8741e-02, 4.8028e-02, -3.8899e-03, -7.2026e-03, 3.5281e-03, -7.1372e-04, 5.2524e-05, 0.0),
    10: (23.759, -1.612e-01, 8.1784e-02, -3.2548e-02, 8.115e-03, -1.087e-03, 7.0149e-05, -1.647e-06, 0.0),
    11: (-9.618, -5.9625e-02, 2.3339e-02, -6.8179e-03, 1.2077e-03, -1.2734e-04, 7.2457e-06, -1.6292e-07, 0.0),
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
