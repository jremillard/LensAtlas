"""US12025777B2/embodiment-12: miniature camera lens, 8 elements, 6.46 mm, f/2.15. RayOptics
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
STOP = 5
EPD = 6.46 / 2.15
HALF_FIELD = 42.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-47.513, 0.92, (1.545, 56.1)),  # 1
    (-39.132, 0.242, None),
    (2.631, 0.895, (1.541, 47.2)),
    (10.4, 0.086, None),
    (0.0, -0.03, None),  # 5: stop
    (7.838, 0.23, (1.686, 18.4)),
    (4.43, 0.555, None),
    (127.247, 0.302, (1.669, 19.5)),
    (18.466, 0.14, None),
    (32.414, 0.687, (1.544, 56)),  # 10
    (-11.385, 0.681, None),
    (9.836, 0.362, (1.566, 37.4)),
    (5.966, 0.305, None),
    (3.844, 0.573, (1.544, 56)),
    (2333.315, 1.3, None),  # 15
    (-11.519, 0.562, (1.534, 56)),
    (3.491, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.414, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (43.423, -3.9839e-04, 1.6479e-04, -1.3934e-05, -9.7774e-07, 1.9204e-07, -7.2372e-09, 0.0, 0.0, 0.0),
    2: (-49.997, -1.6557e-03, 8.3822e-04, -1.9453e-04, 2.2798e-05, -1.3049e-06, 2.7767e-08, 0.0, 0.0, 0.0),
    3: (-0.60447, 3.9705e-03, 1.0146e-03, 9.827e-05, 1.068e-04, -1.3882e-04, 5.3393e-05, -7.1429e-06, 0.0, 0.0),
    4: (-58.107, -1.8569e-02, 2.0596e-02, -1.0701e-02, 3.3618e-03, -5.8509e-04, 4.2137e-05, 0.0, 0.0, 0.0),
    6: (6.7451, -3.0371e-02, 3.1984e-02, -1.7311e-02, 7.1634e-03, -2.7216e-03, 9.0153e-04, -1.435e-04, 0.0, 0.0),
    7: (1.5524, -7.1742e-03, 1.3754e-02, -3.725e-03, -1.1133e-03, 1.2153e-03, -2.0241e-04, 0.0, 0.0, 0.0),
    8: (54.085, -3.1392e-02, 6.7028e-03, -2.7014e-03, -4.6106e-03, 5.1699e-03, -2.201e-03, 3.6822e-04, 0.0, 0.0),
    9: (24.217, -4.2888e-02, 2.1575e-02, -2.4309e-02, 2.0038e-02, -1.1889e-02, 4.5722e-03, -9.5553e-04, 8.1993e-05, 0.0),
    10: (-68.301, -3.3802e-02, 3.0149e-02, -4.3593e-02, 4.3254e-02, -2.7889e-02, 1.1418e-02, -2.799e-03, 3.7277e-04, -2.0753e-05),
    11: (-17.445, -2.2848e-02, 6.6888e-03, -8.631e-03, 7.124e-03, -3.8736e-03, 1.3872e-03, -3.1719e-04, 4.2541e-05, -2.5059e-06),
    12: (-28.244, -5.6304e-02, 4.9283e-02, -3.6924e-02, 1.8108e-02, -5.9339e-03, 1.2688e-03, -1.6869e-04, 1.2567e-05, -3.9797e-07),
    13: (-99.001, -4.8925e-02, 2.2598e-02, -1.0478e-02, 3.5074e-03, -8.4261e-04, 1.418e-04, -1.5455e-05, 9.6412e-07, -2.601e-08),
    14: (-0.80245, -3.0089e-02, 2.1125e-03, -1.5664e-03, 9.3278e-04, -3.4025e-04, 7.1995e-05, -8.7589e-06, 5.7491e-07, -1.5803e-08),
    15: (-7.4949, 2.867e-02, -2.0475e-02, 6.7411e-03, -1.5017e-03, 2.2231e-04, -2.0968e-05, 1.2009e-06, -3.7927e-08, 5.0471e-10),
    16: (4.4198, -3.3857e-02, 1.3531e-03, 1.0042e-03, -1.9454e-04, 1.7727e-05, -9.49e-07, 3.0666e-08, -5.5732e-10, 4.4006e-12),
    17: (-0.86854, -4.2021e-02, 6.8747e-03, -8.7607e-04, 8.194e-05, -5.3894e-06, 2.3759e-07, -6.6157e-09, 1.0497e-10, -7.2479e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
