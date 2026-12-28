"""US10718930B2/embodiment-3: wide-angle lens, 15 elements, 14.69 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 14.69 / 1.85
HALF_FIELD = 55.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2786.654, 2.0, (1.6968, 55.5)),  # 1
    (24.86, 16.1, None),
    (536.422, 1.7, (1.80139, 45.5)),
    (31.89, 11.16, None),
    (-314.471, 1.4, (1.72916, 54.7)),  # 5
    (28.16, 9.83, (1.72047, 34.7)),
    (-95.904, 0.2, None),
    (44.732, 7.7, (1.8, 29.8)),
    (-47.213, 1.5, (1.95906, 17.5)),
    (-113.618, 5.45, None),  # 10
    (39.168, 3.47, (1.804, 46.6)),
    (-91.545, 1.5, (1.744, 44.8)),
    (19.557, 3.55, None),
    (-224.183, 1.3, (1.744, 44.8)),
    (74.076, 0.2, None),  # 15
    (27.322, 5.29, (1.497, 81.5)),
    (-39.876, 5.12, None),
    (0.0, 7.49, None),  # 18: stop
    (-29.862, 2.68, (1.497, 81.5)),
    (-16.839, 1.25, (2.001, 29.1)),  # 20
    (-62.679, 0.21, None),
    (67.542, 1.5, (1.7725, 49.6)),
    (27.002, 10.18, (1.6516, 58.5)),
    (-29.165, 0.19, None),
    (-440.134, 3.18, (1.72903, 54)),  # 25
    (-39.98, 38.33, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 4.2403e-04, -5.42967e-05, 7.18871e-06, -4.32394e-07, -1.15501e-08, 4.04309e-09, -3.02296e-10, 1.05363e-11, -1.24089e-13, -2.15414e-15, 2.01762e-17, 3.00996e-18, -8.38311e-20, 6.81271e-22),
    2: (0.0, 2.24609e-04, -2.53562e-05, 4.96748e-07, 5.45429e-08, -1.08686e-08, 1.01515e-09, -4.39941e-11, 4.9646e-13, 2.98604e-14, -1.89107e-15, 6.2543e-17, -9.20942e-19, 0.0, 0.0),
    3: (0.0, -1.52541e-04, 6.48158e-06, -2.6837e-07, 1.65938e-08, -5.16486e-09, 6.44894e-10, -3.70923e-11, 1.08263e-12, -6.58569e-15, -1.01513e-15, 4.69814e-17, -6.78022e-19, 0.0, 0.0),
    4: (0.0, -4.10527e-05, 1.30725e-05, 8.63037e-08, 3.26968e-08, -4.36813e-09, -2.31311e-10, 5.8821e-11, -3.59363e-12, 8.81223e-14, -5.59882e-16, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 8.67237e-06, 1.10121e-05, -6.83348e-06, 1.95731e-06, -3.3263e-07, 3.43408e-08, -1.89676e-09, 6.7791e-12, 6.55188e-12, -3.89667e-13, 2.47739e-15, 6.50737e-16, -2.81595e-17, 3.82954e-19),
    25: (0.0, -1.5042e-05, -5.99362e-06, -8.04858e-07, 8.73008e-08, -5.95327e-09, 2.21968e-10, -4.75558e-12, 6.43787e-14, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
