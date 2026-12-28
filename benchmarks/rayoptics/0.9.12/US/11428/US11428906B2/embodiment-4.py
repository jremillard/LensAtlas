"""US11428906B2/embodiment-4: miniature camera lens, 7 elements, 6.942 mm, f/1.79. RayOptics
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
EPD = 6.942 / 1.79
HALF_FIELD = 40.77

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.663, None),  # 1: stop
    (2.721, 0.971, (1.545, 55.81)),
    (14.028, 0.253, None),
    (17.334, 0.264, (1.67, 19.39)),
    (5.807, 0.413, None),  # 5
    (635.833, 0.386, (1.67, 19.39)),
    (-990.0, 0.24, None),
    (90.274, 0.756, (1.545, 55.81)),
    (-19.76, 0.764, None),
    (8.414, 0.484, (1.5661, 37.71)),  # 10
    (4.446, 0.249, None),
    (2.912, 0.641, (1.545, 55.81)),
    (10.94, 1.107, None),
    (-9.346, 0.645, (1.5346, 55.69)),
    (4.427, 0.305, None),  # 15
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.511, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -8.3639e-04, 4.9765e-03, -1.0005e-02, 1.1471e-02, -7.9054e-03, 3.3305e-03, -8.4171e-04, 1.1712e-04, -6.9248e-06),
    3: (0.0, -7.2437e-03, 5.9441e-03, -6.0943e-03, 5.0755e-03, -2.8726e-03, 1.0376e-03, -2.327e-04, 2.9894e-05, -1.7233e-06),
    4: (0.0, -1.3298e-02, 7.2909e-03, 8.3756e-03, -1.4437e-02, 1.1064e-02, -4.9967e-03, 1.3573e-03, -2.0336e-04, 1.2814e-05),
    5: (0.0, -1.2195e-02, 2.3479e-02, -2.8199e-02, 3.4818e-02, -3.0547e-02, 1.7331e-02, -6.0245e-03, 1.1701e-03, -9.6765e-05),
    6: (0.0, -1.7675e-02, 1.2413e-02, -2.74e-02, 3.7865e-02, -3.3134e-02, 1.8236e-02, -6.1294e-03, 1.157e-03, -9.3823e-05),
    7: (0.0, -1.5416e-02, 2.1881e-03, 1.9256e-03, -4.3372e-03, 3.587e-03, -1.4749e-03, 2.8328e-04, -6.2501e-06, -3.3834e-06),
    8: (0.0, -2.192e-02, 1.4131e-02, -2.8846e-02, 3.5604e-02, -2.7639e-02, 1.3325e-02, -3.8816e-03, 6.2449e-04, -4.2271e-05),
    9: (0.0, -1.6894e-02, -3.5964e-03, 6.2859e-03, -6.8187e-03, 4.2638e-03, -1.6506e-03, 3.8725e-04, -5.0636e-05, 2.8448e-06),
    10: (0.0, -2.7168e-02, 9.5855e-03, -4.1726e-03, 1.1829e-03, -2.7844e-04, 5.2571e-05, -7.2696e-06, 6.059e-07, -2.1036e-08),
    11: (0.0, -6.4856e-02, 2.0503e-02, -5.3461e-03, 8.0469e-04, -5.3679e-05, -2.5468e-06, 8.4026e-07, -6.6178e-08, 1.849e-09),
    12: (-0.92853, -3.3601e-02, 2.4726e-03, -1.9233e-04, 1.3536e-04, -9.2188e-05, 2.0846e-05, -2.1378e-06, 1.0443e-07, -1.9882e-09),
    13: (0.0, 1.2503e-02, -1.2644e-02, 4.3234e-03, -9.6098e-04, 1.281e-04, -9.8386e-06, 4.1391e-07, -8.2334e-09, 4.6496e-11),
    14: (0.0, -4.8062e-02, 6.394e-03, 8.3875e-06, -6.4699e-05, 6.563e-06, -3.2944e-07, 9.3429e-09, -1.4325e-10, 9.2688e-13),
    15: (-0.38647, -4.6295e-02, 8.6201e-03, -1.2978e-03, 1.4365e-04, -1.0818e-05, 5.2315e-07, -1.5342e-08, 2.4667e-10, -1.6608e-12),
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
