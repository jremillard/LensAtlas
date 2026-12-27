"""US10641996B2/embodiment-2: miniature camera lens, 6 elements, 4.179 mm, f/1.82. RayOptics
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
EPD = 4.179 / 1.82
HALF_FIELD = 37.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4, None),  # 1: stop
    (1.68662, 0.562, (1.5441, 56.04)),
    (5.00226, 0.046, None),
    (4.3243, 0.226, (1.6614, 20.41)),
    (2.53903, 0.279, None),  # 5
    (3.06567, 0.393, (1.5441, 56.04)),
    (6.68294, 0.458, None),
    (5.41132, 0.293, (1.6398, 23.27)),
    (4.67508, 0.356, None),
    (6.75979, 0.589, (1.5441, 56.04)),  # 10
    (-4.50657, 0.23, None),
    (10.02818, 0.411, (1.5441, 56.04)),
    (1.42731, 0.35, None),
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.377, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.018622, -8.9916e-03, 2.6716e-02, -7.767e-02, 9.4983e-02, -6.6268e-02, 1.9326e-02, -2.3477e-03, 0.0, 0.0),
    3: (-1.5152, -1.1791e-01, 2.7331e-01, -4.0282e-01, 2.9148e-01, -9.4978e-02, 4.6819e-03, 2.022e-03, 0.0, 0.0),
    4: (-1.877, -1.776e-01, 4.2258e-01, -5.5801e-01, 3.913e-01, -1.0142e-01, -1.3468e-02, 7.507e-03, 0.0, 0.0),
    5: (0.18088, -1.1748e-01, 3.193e-01, -4.6111e-01, 4.3581e-01, -2.5493e-01, 1.0989e-01, -2.8935e-02, 0.0, 0.0),
    6: (0.22705, -6.3146e-02, 3.8893e-02, 3.5544e-02, -2.8003e-01, 4.5703e-01, -3.2642e-01, 8.986e-02, 0.0, 0.0),
    7: (-13.068, -5.9907e-02, 7.2847e-03, 8.6036e-02, -3.2413e-01, 4.1813e-01, -2.611e-01, 6.5698e-02, 0.0, 0.0),
    8: (0.47347, -1.4389e-01, 7.508e-03, 1.5522e-01, -3.5328e-01, 3.3406e-01, -1.6506e-01, 3.1936e-02, 0.0, 0.0),
    9: (1.4876, -1.6692e-01, 7.6734e-02, -4.0102e-02, 1.1374e-02, -7.7899e-03, 6.0219e-03, -1.1745e-03, 0.0, 0.0),
    10: (2.6135, -3.7496e-03, -4.4209e-02, -9.6328e-03, 2.6575e-02, -2.287e-02, 6.6676e-03, 4.3161e-04, -3.9526e-04, 3.3278e-05),
    11: (-35.687, 5.6222e-02, -4.3414e-02, 2.6362e-02, -2.1754e-02, 1.0857e-02, -3.0672e-03, 5.1465e-04, -4.9438e-05, 2.1043e-06),
    12: (-3.1194, -3.0593e-01, 1.9828e-01, -7.7618e-02, 2.1679e-02, -4.5053e-03, 7.1941e-04, -8.7632e-05, 7.1665e-06, -2.7824e-07),
    13: (-7.6463, -1.4911e-01, 8.4572e-02, -3.3102e-02, 7.5207e-03, -7.9087e-04, -1.7774e-05, 1.3221e-05, -1.2144e-06, 3.7065e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
