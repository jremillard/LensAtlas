"""US11543628B2/embodiment-2: miniature camera lens, 8 elements, 6.796 mm, f/1.95. RayOptics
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
STOP = 1  # the stop is -0.744 in front of it, no result depends on that
EPD = 6.796 / 1.95
HALF_FIELD = 40.635

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.36876, 1.119, (1.4586, 90.19)),  # 1: stop
    (7.11297, 0.025, None),
    (8.4088, 0.29, (1.6797, 18.42)),
    (7.02143, 0.387, None),
    (8.2486, 0.35, (1.6797, 18.42)),  # 5
    (8.32652, 0.4, None),
    (-7.32436, 0.566, (1.5346, 55.69)),
    (-3.01947, 0.05, None),
    (-7.51622, 0.5, (1.5346, 55.69)),
    (-25.80239, 0.78, None),  # 10
    (-36.23215, 0.5, (1.5661, 37.71)),
    (28.94551, 0.05, None),
    (5.70507, 0.63, (1.5444, 55.82)),
    (11.08959, 0.587, None),
    (-92.57578, 0.68, (1.5346, 55.69)),  # 15
    (3.33456, 0.5, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.345, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.6089e-02, 4.5035e-02, -6.718e-02, 5.9917e-02, -3.3434e-02, 1.1811e-02, -2.5747e-03, 3.1773e-04, -1.7188e-05),
    2: (0.0, -1.3184e-02, -3.3708e-02, 7.1662e-02, -7.4066e-02, 4.7928e-02, -1.9415e-02, 4.7479e-03, -6.4505e-04, 3.7594e-05),
    3: (0.0, -6.7599e-03, -2.7011e-02, 6.4415e-02, -7.2521e-02, 5.1381e-02, -2.2848e-02, 6.1968e-03, -9.381e-04, 6.0911e-05),
    4: (0.0, -8.4584e-03, 4.0236e-02, -8.3592e-02, 1.1106e-01, -9.3683e-02, 5.092e-02, -1.726e-02, 3.3324e-03, -2.782e-04),
    5: (0.0, -2.5838e-02, 1.1048e-02, -4.4833e-02, 6.7752e-02, -6.2659e-02, 3.6486e-02, -1.2999e-02, 2.6234e-03, -2.3146e-04),
    6: (0.0, -1.6343e-02, -1.0889e-03, -1.1942e-02, 1.6087e-02, -1.2017e-02, 5.5431e-03, -1.5327e-03, 2.5581e-04, -2.0793e-05),
    7: (0.0, 3.7662e-03, -2.8912e-02, 4.658e-02, -4.9788e-02, 3.1388e-02, -1.21e-02, 2.6957e-03, -2.8255e-04, 7.4246e-06),
    8: (0.0, 4.9914e-02, -5.2257e-02, 4.464e-02, -3.6505e-02, 2.3445e-02, -1.0544e-02, 3.0323e-03, -4.925e-04, 3.4227e-05),
    9: (0.0, 4.1951e-02, -5.7259e-02, 4.9918e-02, -3.5396e-02, 1.7723e-02, -5.9165e-03, 1.2579e-03, -1.5326e-04, 8.0634e-08),
    10: (0.0, -1.565e-02, -1.3835e-03, 5.4819e-03, -6.5209e-03, 3.7862e-03, -1.2702e-03, 2.523e-04, -2.73e-05, 1.229e-08),
    11: (0.0, 4.5576e-03, -8.041e-03, 5.5113e-03, -3.9356e-03, 1.6729e-03, -4.4674e-04, 7.2593e-05, -6.5251e-06, 2.4965e-07),
    12: (0.0, 5.2588e-04, -3.223e-03, 6.3657e-04, -1.3549e-04, 3.1145e-05, -4.3627e-06, 3.3455e-07, -1.3274e-08, 2.1578e-10),
    13: (0.0, -1.1479e-02, -6.4349e-03, 1.3541e-03, -2.8062e-05, -1.7952e-05, 2.3947e-06, -1.3695e-07, 3.7347e-09, -3.828e-11),
    14: (0.0, 1.1576e-02, -1.2103e-02, 3.5909e-03, -5.9591e-04, 6.2993e-05, -4.4229e-06, 2.008e-07, -5.3019e-09, 6.1234e-11),
    15: (0.0, -3.2712e-02, 1.4591e-03, 1.5868e-03, -3.6533e-04, 3.7809e-05, -2.2026e-06, 7.4895e-08, -1.3819e-09, 1.0914e-11),
    16: (-1.0, -4.5012e-02, 8.0913e-03, -1.101e-03, 1.0859e-04, -7.7787e-03, 3.8929e-07, -1.264e-08, 2.3647e-10, -1.9269e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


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
