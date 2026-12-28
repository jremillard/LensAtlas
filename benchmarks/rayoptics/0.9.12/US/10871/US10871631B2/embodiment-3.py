"""US10871631B2/embodiment-3: miniature camera lens, 6 elements, 4.117 mm, f/2.19. RayOptics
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
EPD = 4.117 / 2.19
HALF_FIELD = 43.19

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.14, 0.419, (1.5449, 55.93)),
    (10.446, 0.035, None),
    (4.51, 0.333, (1.9229, 18.9)),
    (3.542, 0.357, None),  # 5
    (-4.12, 0.22, (1.6713, 19.24)),
    (-12.095, 0.073, None),
    (6.185, 0.53, (1.5352, 56.09)),
    (-13.569, 0.665, None),
    (10.76, 0.606, (1.5352, 56.09)),  # 10
    (-2.193, 0.834, None),
    (-1.535, 0.295, (1.5352, 56.09)),
    (6.769, 0.136, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.036751, 1.2763e-02, 9.5381e-03, -1.2592e-02, 1.548e-02, -3.0713e-03, -1.2895e-03, 4.0992e-03),
    3: (-100.78, 1.8512e-03, -1.9387e-03, 2.0084e-02, 4.9803e-03, -9.9459e-04, 6.3646e-03, 1.5013e-03),
    4: (-12.892, -2.831e-02, -5.4877e-03, 1.4006e-02, 1.2882e-02, 2.8519e-03, -5.2619e-03, -2.1415e-03),
    5: (1.3753, -5.8366e-02, -9.1266e-03, 3.0208e-04, 1.3706e-03, 5.7163e-03, 3.7472e-03, -7.794e-03),
    6: (11.249, -2.3798e-02, -4.3205e-03, -1.5306e-02, 2.2606e-03, 2.6912e-04, -3.7356e-03, 8.8398e-03),
    7: (45.979, -3.498e-02, 4.5351e-02, 1.7267e-02, -1.9086e-02, 1.6183e-03, -3.5215e-03, 2.997e-03),
    8: (0.32475, -9.7763e-02, 5.2448e-02, -2.4432e-03, -2.394e-03, -3.1707e-04, -2.6807e-04, 3.7796e-04),
    9: (27.712, -7.344e-02, -5.091e-03, -1.2534e-03, 2.9635e-03, -3.7053e-04, 1.8814e-04, 3.1491e-04),
    10: (19.051, -2.5786e-02, 3.5275e-03, -3.6787e-03, 2.8572e-04, 3.71e-06, 2.0635e-06, 1.6677e-06),
    11: (-0.37645, 3.2287e-02, 4.747e-03, -1.8616e-03, 2.5665e-04, -1.8885e-06, -3.1367e-07, -2.1944e-07),
    12: (-2.9164, -3.9948e-02, 8.1136e-03, 1.4528e-04, -6.3495e-05, -7.9454e-06, 1.5464e-06, -6.797e-08),
    13: (3.6177, -2.892e-02, 3.1143e-03, -2.8765e-04, 7.3979e-06, -3.9549e-06, 7.5449e-07, -4.1468e-08),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
