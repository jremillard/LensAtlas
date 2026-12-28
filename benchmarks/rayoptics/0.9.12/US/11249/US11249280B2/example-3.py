"""US11249280B2/example-3: miniature camera lens, 7 elements, 4.283 mm, f/1.59. RayOptics 0.9.12.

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
EPD = 4.283 / 1.59
HALF_FIELD = 39.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.097707, 0.484782, (1.546, 56.114)),  # 1
    (3.212251, 0.123479, None),
    (2.895677, 0.623098, (1.546, 56.114)),
    (-16.0261, 0.02, None),
    (4.647233, 0.2, (1.679, 19.236)),  # 5: stop
    (2.307581, 0.603147, None),
    (-1200.0, 0.298374, (1.679, 19.236)),
    (-1200.0, 0.210734, None),
    (3.365553, 0.307211, (1.546, 56.114)),
    (3.293292, 0.236544, None),  # 10
    (3.258679, 0.377621, (1.679, 19.236)),
    (2.681749, 0.140868, None),
    (1.558894, 0.541106, (1.537, 53.955)),
    (1.37, 0.243037, None),
    (0.0, 0.11, (1.5187, 64.1664)),  # 15
    (0.0, 0.669948, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-7.583, 7.07e-02, -8.15e-02, 5.42e-02, -4.79e-02, 2.09e-02, -1.1e-03, -1.3e-03, 2e-04, 0.0),
    2: (-20.327, -5.2e-03, -1.116e-01, 6.03e-02, 2.21e-02, -3.13e-02, 9.8e-03, -2e-04, -3e-04, 0.0),
    3: (-0.2671, -3.65e-02, -3.11e-02, -1.59e-02, 8e-02, -1.64e-02, -4e-02, 2.65e-02, -5.1e-03, 0.0),
    4: (0.0, 2.21e-02, -9.6e-02, 7.22e-02, 9.09e-02, -2.138e-01, 1.659e-01, -5.96e-02, 8.3e-03, 0.0),
    5: (-4.5253, -6.97e-02, 4.32e-02, -1.46e-01, 4.306e-01, -6.073e-01, 4.481e-01, -1.664e-01, 2.47e-02, 0.0),
    6: (0.5431, -9.8e-02, 1.133e-01, -1.737e-01, 2.753e-01, -3.038e-01, 2.109e-01, -8.18e-02, 1.49e-02, 0.0),
    7: (0.0, -1.94e-02, -7.42e-02, 1.045e-01, -1.099e-01, 1.045e-01, -8.88e-02, 4.59e-02, -9.8e-03, 0.0),
    8: (0.0, -1.29e-02, -9.75e-02, 4.64e-02, 4.72e-02, -7.02e-02, 3.3e-02, -5.4e-03, 0.0, 0.0),
    9: (-43.017, 1.335e-01, -1.604e-01, 7.03e-02, -2.77e-02, 1.68e-02, -1e-02, 3e-03, -3e-04, 0.0),
    10: (-5.2037, -2.85e-02, 6.84e-02, -1.295e-01, 1.018e-01, -4.63e-02, 1.25e-02, -1.8e-03, 1e-04, 0.0),
    11: (-1.699, 2.74e-02, -1.873e-01, 1.887e-01, -1.26e-01, 5.12e-02, -1.18e-02, 1.4e-03, -7e-05, 0.0),
    12: (-0.0013, -7.88e-02, -3.14e-02, 3.55e-02, -2.06e-02, 7.2e-03, -1.4e-03, 1e-04, -6e-06, 0.0),
    13: (-0.8015, -4.138e-01, 1.98e-01, -6.35e-02, 1.57e-02, -3e-03, 4e-04, -4e-05, 2e-06, -5e-08),
    14: (-1.2781, -3e-01, 1.664e-01, -6.96e-02, 2.1e-02, -4.4e-03, 6e-04, -5e-05, 3e-06, -5e-08),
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
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
