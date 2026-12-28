"""US11002943B2/example-4: miniature camera lens, 7 elements, 3.97 mm, f/1.59. RayOptics 0.9.12.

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
EPD = 3.97 / 1.59
HALF_FIELD = 39.77

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.944433, 0.44936, (1.546, 56.114)),  # 1
    (2.977539, 0.114456, None),
    (2.684097, 0.57757, (1.546, 56.114)),
    (-14.8551, 0.018539, None),
    (4.307671, 0.185386, (1.679, 19.236)),  # 5: stop
    (2.138972, 0.559077, None),
    (-1112.32, 0.276572, (1.679, 19.236)),
    (-1112.32, 0.195337, None),
    (3.11964, 0.284764, (1.546, 56.114)),
    (3.052659, 0.21926, None),  # 10
    (3.020575, 0.350029, (1.679, 19.236)),
    (2.4858, 0.130575, None),
    (1.44499, 0.501569, (1.537, 53.955)),
    (1.27, 0.243037, None),
    (0.0, 0.11, (1.5187, 64.1664)),  # 15
    (0.0, 0.596879, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-7.583, 8.88e-02, -1.19e-01, 9.23e-02, -9.48e-02, 4.82e-02, -3e-03, -4.2e-03, 8e-04, 0.0),
    2: (-20.327, -6.6e-03, -1.632e-01, 1.025e-01, 4.38e-02, -7.22e-02, 2.62e-02, -5e-04, -1.1e-03, 0.0),
    3: (-0.2671, -4.59e-02, -4.55e-02, -2.7e-02, 1.584e-01, -3.77e-02, -1.072e-01, 8.26e-02, -1.86e-02, 0.0),
    4: (0.0, 2.77e-02, -1.403e-01, 1.228e-01, 1.799e-01, -4.927e-01, 4.448e-01, -1.86e-01, 3e-02, 0.0),
    5: (-4.5253, -8.75e-02, 6.31e-02, -2.483e-01, 8.524e-01, -1.3993e+00, 1.2015e+00, -5.193e-01, 8.98e-02, 0.0),
    6: (0.5431, -1.23e-01, 1.655e-01, -2.954e-01, 5.449e-01, -6.999e-01, 5.654e-01, -2.554e-01, 5.41e-02, 0.0),
    7: (0.0, -2.43e-02, -1.085e-01, 1.778e-01, -2.176e-01, 2.407e-01, -2.382e-01, 1.432e-01, -3.56e-02, 0.0),
    8: (0.0, -1.62e-02, -1.425e-01, 7.88e-02, 9.35e-02, -1.616e-01, 8.85e-02, -1.69e-02, 0.0, 0.0),
    9: (-43.017, 1.677e-01, -2.344e-01, 1.196e-01, -5.48e-02, 3.87e-02, -2.69e-02, 9.4e-03, -1.2e-03, 0.0),
    10: (-5.2037, -3.58e-02, 9.99e-02, -2.203e-01, 2.016e-01, -1.066e-01, 3.35e-02, -5.7e-03, 4e-04, 0.0),
    11: (-1.699, 3.43e-02, -2.737e-01, 3.209e-01, -2.494e-01, 1.179e-01, -3.16e-02, 4.5e-03, -3e-04, 0.0),
    12: (-0.0013, -9.89e-02, -4.58e-02, 6.03e-02, -4.08e-02, 1.65e-02, -3.8e-03, 5e-04, -2e-05, 0.0),
    13: (-0.8015, -5.195e-01, 2.893e-01, -1.079e-01, 3.11e-02, -6.9e-03, 1.1e-03, -1e-04, 7e-06, -2e-07),
    14: (-1.2781, -3.766e-01, 2.432e-01, -1.184e-01, 4.16e-02, -1e-02, 1.6e-03, -2e-04, 9e-06, -2e-07),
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
