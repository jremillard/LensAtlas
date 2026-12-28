"""US12242033B2/embodiment-4: miniature camera lens, 9 elements, 7.77 mm, f/1.98. RayOptics 0.9.12.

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
EPD = 7.77 / 1.98
HALF_FIELD = 41.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.7341, None),  # 1: stop
    (3.0718, 0.7577, (1.55, 56.1)),
    (11.2361, 0.1052, None),
    (7.7598, 0.25, (1.68, 19.2)),
    (4.8202, 0.315, None),  # 5
    (9.2076, 0.3627, (1.55, 56.1)),
    (12.4379, 0.4127, None),
    (74.1038, 0.3272, (1.65, 23.5)),
    (-500.0, 0.2299, None),
    (-10.7281, 0.4018, (1.55, 56.1)),  # 10
    (-7.8106, 0.1338, None),
    (500.0, 0.365, (1.68, 19.2)),
    (16.6104, 0.489, None),
    (224.2802, 0.476, (1.57, 37.3)),
    (-17.1828, 0.8019, None),  # 15
    (5.8946, 0.9705, (1.55, 56.1)),
    (39.2474, 1.3012, None),
    (-3.8326, 0.6572, (1.55, 56.1)),
    (11.838, 0.1306, None),
    (0.0, 0.21, (1.52, 64.2)),  # 20
    (0.0, 0.6424, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0316, -5.9094e-04, 2.9653e-03, -4.9051e-03, 4.6199e-03, -2.6999e-03, 9.7896e-04, -2.1561e-04, 2.6434e-05, -1.3917e-06),
    3: (-2.4456, -9.1567e-04, -4.192e-03, 9.6386e-03, -1.0186e-02, 6.2577e-03, -2.355e-03, 5.3552e-04, -6.7694e-05, 3.651e-06),
    4: (1.2095, -7.1516e-04, 8.5682e-05, 6.5828e-03, -8.8742e-03, 6.3024e-03, -2.6628e-03, 6.7438e-04, -9.5043e-05, 5.7466e-06),
    5: (0.0622, 3.9012e-03, -3.9053e-03, 1.3934e-02, -1.749e-02, 1.2836e-02, -5.7785e-03, 1.582e-03, -2.423e-04, 1.5886e-05),
    6: (12.6994, -6.6363e-03, 2.8209e-03, -2.9886e-03, 2.2917e-03, -6.9395e-04, -8.4575e-05, 1.365e-04, -3.7331e-05, 3.3701e-06),
    7: (-30.3747, -2.6222e-03, -3.077e-03, 6.7096e-03, -7.8172e-03, 5.7816e-03, -2.6616e-03, 7.5299e-04, -1.187e-04, 8.0228e-06),
    8: (0.0, -9.1558e-03, -1.1051e-02, 1.5335e-02, -1.6162e-02, 1.1049e-02, -4.8568e-03, 1.3081e-03, -1.9566e-04, 1.2351e-05),
    9: (0.0, -1.8302e-03, -2.4425e-02, 2.8802e-02, -2.4481e-02, 1.3587e-02, -4.8473e-03, 1.0687e-03, -1.3294e-04, 7.1762e-06),
    10: (0.0, 1.1249e-02, -2.9398e-02, 1.8193e-02, -6.3351e-03, -6.1674e-04, 1.5147e-03, -5.8323e-04, 9.8232e-05, -6.282e-06),
    11: (0.0, 1.9911e-02, -4.9015e-02, 4.3425e-02, -2.5339e-02, 9.3672e-03, -2.1768e-03, 3.0886e-04, -2.4705e-05, 8.7652e-07),
    12: (0.0, -7.866e-03, -2.6518e-02, 2.8351e-02, -1.5612e-02, 5.202e-03, -1.0838e-03, 1.3767e-04, -9.7291e-06, 2.9037e-07),
    13: (0.0, -1.8126e-02, -4.0804e-03, 6.1972e-03, -2.9755e-03, 8.1381e-04, -1.3769e-04, 1.4255e-05, -8.3113e-07, 2.1017e-08),
    14: (0.0, -3.6787e-03, -7.6198e-04, -3.2076e-04, 1.936e-04, -7.0375e-05, 1.5794e-05, -2.0525e-06, 1.3987e-07, -3.8019e-09),
    15: (0.0, -9.3166e-03, 1.3205e-03, -2.0003e-04, -5.1623e-05, 2.0468e-05, -2.5313e-06, 1.4459e-07, -3.5367e-09, 1.8081e-11),
    16: (-1.1487, -8.6417e-03, -5.6077e-04, 1.7649e-04, -3.8042e-05, 5.0693e-06, -3.8701e-07, 1.6871e-08, -3.9238e-10, 3.7821e-12),
    17: (0.0, 4.2506e-03, -2.5166e-03, 3.7948e-04, -4.1623e-05, 3.4773e-06, -1.9678e-07, 6.8324e-09, -1.3023e-10, 1.0431e-12),
    18: (-1.3356, 1.3863e-03, -1.493e-03, 2.8883e-04, -2.4198e-05, 1.1421e-06, -3.2681e-08, 5.6459e-10, -5.4333e-12, 2.2404e-14),
    19: (0.0, -6.0792e-03, 2.015e-04, 1.4781e-05, -1.9033e-06, 8.8463e-08, -2.226e-09, 3.159e-11, -2.2996e-13, 6.1669e-16),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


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
