"""US12055792B2/table-7: miniature camera lens, 7 elements, 5.69 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.69 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 38.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.13, 1.025, (1.544, 56.1)),  # 1: stop
    (10.48, 0.157, None),
    (19.95, 0.23, (1.671, 19.3)),
    (5.44, 0.556, None),
    (-14.09, 0.34, (1.646, 23.5)),  # 5
    (-4.38, 0.057, None),
    (-22.99, 0.27, (1.671, 19.3)),
    (15.23, 0.485, None),
    (-2.78, 0.32, (1.646, 23.5)),
    (-4.42, 0.182, None),  # 10
    (3.06, 0.825, (1.544, 56.1)),
    (-25.36, 0.781, None),
    (-12.68, 0.4, (1.544, 56.1)),
    (3.06, 0.211, None),
    (0.0, 0.21, (1.514, 64.2)),  # 15
    (0.0, 0.65, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.2187, 3.3e-03, 1e-04, 5.6e-03, -1.07e-02, 1.09e-02, -6.5e-03, 2.2e-03, -4e-04, 3e-05),
    2: (-34.68, 4e-04, 3.3e-03, -1.08e-02, 1.73e-02, -1.64e-02, 9.5e-03, -3.3e-03, 6e-04, -5e-05),
    3: (78.603, 6.5e-03, -2.13e-02, 6.67e-02, -1.032e-01, 1.017e-01, -6.36e-02, 2.45e-02, -5.3e-03, 5e-04),
    4: (11.829, 1.59e-02, -6.05e-02, 2.083e-01, -4.195e-01, 5.505e-01, -4.672e-01, 2.48e-01, -7.48e-02, 9.8e-03),
    5: (94.582, 1.08e-02, -8.92e-02, 1.891e-01, -3.568e-01, 4.679e-01, -4.118e-01, 2.277e-01, -7.04e-02, 9.2e-03),
    6: (-11.139, 1.544e-01, -5.625e-01, 9.476e-01, -1.0696e+00, 8.178e-01, -4.21e-01, 1.416e-01, -2.83e-02, 2.5e-03),
    7: (98.995, 1.543e-01, -5.864e-01, 8.753e-01, -8.369e-01, 5.338e-01, -2.198e-01, 5.54e-02, -7.7e-03, 5e-04),
    8: (-99.0, 2.99e-02, -1.663e-01, 1.968e-01, -1.502e-01, 7.93e-02, -2.87e-02, 6.9e-03, -1e-03, 6e-05),
    9: (-4.106, 7.2e-02, -8.32e-02, 7.88e-02, -5.26e-02, 2.3e-02, -6.9e-03, 1.4e-03, -2e-04, 9e-06),
    10: (-0.3975, 3e-03, -2.96e-02, 4.48e-02, -2.73e-02, 9e-03, -1.8e-03, 2e-04, -1e-05, 3e-07),
    11: (-9.2356, -1.43e-02, -3.8e-03, 4.5e-03, -1.7e-03, 3e-04, -3e-05, 2e-06, -7e-08, 1e-09),
    12: (-99.0, 4.27e-02, -3.49e-02, 1.35e-02, -3.1e-03, 5e-04, -5e-05, 3e-06, -9e-08, 1e-09),
    13: (2.705, -5.77e-02, 8.9e-03, -1.2e-03, 7e-04, -2e-04, 2e-05, -2e-06, 6e-08, -8e-10),
    14: (-8.3478, -5.06e-02, 1.3e-02, -2.7e-03, 5e-04, -6e-05, 4e-06, -2e-07, 5e-09, -5e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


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
# From surface 14, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[13:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
