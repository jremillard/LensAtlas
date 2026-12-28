"""US10416414B2/embodiment-2: miniature camera lens, 7 elements, 3.863 mm, f/2.15. RayOptics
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
HALF_FIELD = 37.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (32.943, 0.22, (1.6713, 19.24)),
    (11.689, 0.03, None),
    (1.891, 0.563, (1.5352, 56.09)),
    (-254.83, 0.471, None),  # 5
    (-26.246, 0.421, (1.6397, 23.53)),
    (11.109, 0.243, None),
    (-3.247, 0.315, (1.6397, 23.53)),
    (-3.021, 0.251, None),
    (-2.25, 0.689, (1.5352, 56.09)),  # 10
    (-0.856, 0.035, None),
    (6.945, 0.368, (1.882, 37.22)),
    (4.815, 0.05, None),
    (2.312, 0.35, (2.0018, 19.32)),
    (1.033, 0.785, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.3846e-02, 1.7753e-02, -3.4523e-02, -5.0166e-02, 1.1911e-01, -4.5646e-02, -1.0487e-02),
    3: (0.0, 1.2634e-02, -8.6416e-02, 6.193e-02, 8.3634e-04, -3.706e-03, 0.0, 0.0),
    4: (-0.87599, 3.3753e-02, -1.2101e-01, 8.3568e-02, 3.5766e-02, -9.4977e-02, 1.1977e-02, 2.7482e-02),
    5: (0.0, -5.2731e-02, 3.4242e-02, -1.81e-01, 1.6121e-01, 3.7696e-02, -1.6901e-01, 9.0253e-02),
    6: (149.98, -1.1568e-01, 1.2267e-02, -7.9378e-02, 2.6625e-02, 2.8281e-02, 4.3221e-02, -3.1675e-02),
    7: (0.0, -5.51e-02, 1.0876e-02, -3.7138e-02, 2.2737e-03, 5.9097e-03, 2.2079e-03, -4.4206e-03),
    8: (6.399, -4.2765e-02, 2.3157e-02, 3.2742e-02, -1.3431e-02, -4.6926e-03, 1.2062e-03, -1.3978e-04),
    9: (2.1204, -8.7003e-02, 5.0596e-02, -8.3029e-03, 1.4388e-02, 3.3742e-03, -5.1312e-03, 1.1382e-03),
    10: (-0.5381, 2.0358e-03, 2.7018e-02, -8.9642e-03, -2.0604e-03, 1.2e-03, -7.6233e-04, 2.9129e-06),
    11: (-3.1191, -3.2935e-02, 2.0217e-02, -2.4462e-03, 1.8808e-04, -2.7254e-04, -6.182e-05, 1.1709e-06),
    12: (0.0, -2.884e-02, 3.6136e-03, -9.204e-05, -1.1382e-04, 2.7027e-05, -1.1461e-06, -1.072e-07),
    13: (-6.0, -1.3611e-02, -2.4182e-03, 3.6155e-04, -1.2177e-04, 1.3512e-05, -1.1833e-07, 1.1713e-07),
    14: (-4.1094, -4.243e-02, 4.2826e-03, -4.3891e-04, -1.5135e-05, 9.6651e-07, 2.2832e-07, 1.4188e-07),
    15: (-6.0141, -3.0896e-02, 3.0221e-03, -5.9898e-05, -1.0876e-05, 3.0986e-07, -1.4676e-07, 2.2387e-08),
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
