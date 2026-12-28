"""US11181719B2/example-24: miniature camera lens, 7 elements, 4.586 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 4.586 / 1.79
HALF_FIELD = 38.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.747305824, 0.6964434, (1.546, 56.114)),  # 1
    (9.408357314, 0.025, None),
    (2.976586304, 0.23, (1.667, 20.353)),
    (1.956424017, 0.3428009, None),  # 4: stop
    (16.8676436, 0.2300239, (1.667, 20.353)),  # 5
    (16.01257049, 0.0294424, None),
    (7.314351738, 0.356959, (1.546, 56.114)),
    (17.39191974, 0.3707783, None),
    (11.56172447, 0.3608202, (1.656, 21.525)),
    (6.918405514, 0.2917084, None),  # 10
    (-97.16346173, 0.5907913, (1.656, 21.525)),
    (17.27666898, 0.0301253, None),
    (1.932241094, 0.8257708, (1.546, 56.114)),
    (1.739016534, 0.2207138, None),
    (0.0, 0.21, (1.518, 64.197)),  # 15
    (0.0, 0.6498919, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.3029, 3.4e-04, 2.484e-02, -6.45e-02, 8.868e-02, -7.57e-02, 3.73e-02, -1.09e-02, 1.39e-03, 0.0),
    2: (0.99973, -3.85e-02, 5.948e-02, -6.39e-02, 5.21e-03, 5.52e-02, -6.24e-02, 2.956e-02, -5.4e-03, 0.0),
    3: (-1.759, -5.59e-02, 7.693e-02, -8.4e-02, 9.591e-02, -7.11e-02, 3.087e-02, -2.6e-03, -1.2e-03, 0.0),
    4: (-0.2233, -2.2e-02, -1.53e-02, 1.3577e-01, -2.648e-01, 3.3105e-01, -2.167e-01, 5.099e-02, 9.76e-03, 0.0),
    5: (-0.8179, -9.2e-03, -1.03e-02, -1.607e-01, 6.3034e-01, -1.1881e+00, 1.27457e+00, -7.449e-01, 1.8468e-01, 0.0),
    6: (-0.0005, 1.997e-02, -1.312e-01, 1.1419e-01, -1.4e-03, 6.32e-02, -1.761e-01, 1.3356e-01, -3.35e-02, 0.0),
    7: (-31.717, 2.656e-02, -9.35e-02, -1.04e-02, 2.126e-01, -2.049e-01, 5.41e-02, 2.004e-02, -9.8e-03, 0.0),
    8: (-1.0151, -3.15e-02, 2.884e-02, -7.14e-02, 9.345e-02, -1.394e-01, 1.7678e-01, -1.344e-01, 5.241e-02, -7.6e-03),
    9: (0.382, -1.094e-01, 3.271e-02, -8.26e-02, 2.1377e-01, -3.162e-01, 2.4272e-01, -9.62e-02, 1.564e-02, 0.0),
    10: (-27.524, -3.94e-02, -1.17e-01, 1.6282e-01, -1.238e-01, 5.513e-02, -1.44e-02, 2.27e-03, -2e-04, 0.0),
    11: (23.2031, 1.8019e-01, -2.793e-01, 2.2076e-01, -1.258e-01, 4.75e-02, -1.13e-02, 1.59e-03, -1e-04, 0.0),
    12: (-49.948, 3.358e-02, -3.62e-02, 9.83e-03, -1.1e-03, -1e-04, 7.6e-05, -1e-05, 6.1e-07, 0.0),
    13: (-1.8504, -2.437e-01, 1.0759e-01, -3.1e-02, 6.61e-03, -1e-03, 1e-04, -6e-06, 1.5e-07, 0.0),
    14: (-0.8299, -1.73e-01, 6.293e-02, -1.96e-02, 4.38e-03, -6e-04, 5.8e-05, -3e-06, 6.1e-08, 0.0),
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
