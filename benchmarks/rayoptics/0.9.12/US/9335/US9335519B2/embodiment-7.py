"""US9335519B2/embodiment-7: miniature camera lens, 6 elements, 3.42 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.42 / 2.4
HALF_FIELD = 44.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.23432, 0.513199, (1.583, 30.2)),  # 1
    (3.50342, 0.110201, None),
    (0.0, 0.044887, None),  # 3: stop
    (23.50347, 0.551374, (1.53, 55.8)),
    (-5.63405, 0.213386, None),  # 5
    (-3.58109, 0.366481, (1.64, 23.3)),
    (-23.3688, 0.087352, None),
    (-6.16082, 1.196161, (1.565, 58)),
    (-3.33977, 0.366372, None),
    (-11.5528, 0.781785, (1.565, 58)),  # 10
    (-1.04073, 0.05, None),
    (6.05551, 0.742771, (1.565, 54.5)),
    (0.92116, 0.8, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.395191, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.49131, 8.59106e-03, 1.20367e-02, -1.25382e-02, 8.67534e-03, 0.0, 0.0),
    2: (-10.345704, 1.04091e-01, 7.74499e-02, -1.85107e-01, 3.92295e-01, 0.0, 0.0),
    4: (33.098625, 3.70761e-03, 1.73344e-02, -1.08809e-01, 1.99307e-01, 0.0, 0.0),
    5: (-12.410541, -1.16308e-01, -6.68013e-02, -5.54356e-02, -4.76882e-02, 0.0, 0.0),
    6: (-1.131371, -1.67518e-01, -8.2304e-02, -2.80179e-02, -1.42312e-01, 0.0, 0.0),
    7: (50.0, -9.07454e-03, -1.54396e-02, 9.76584e-03, -7.24296e-03, 0.0, 0.0),
    8: (-50.0, 2.43294e-03, -1.53774e-02, 1.26876e-02, -7.89194e-03, 8.79729e-05, -2.37936e-05),
    9: (-11.057917, -7.81428e-02, -9.16372e-04, -1.32116e-03, -1.98095e-05, 7.67068e-07, -4.82594e-06),
    10: (31.798924, -3.77048e-02, 1.96088e-03, 6.18678e-04, 1.71311e-04, 2.9286e-06, 2.96632e-07),
    11: (-3.311421, -4.28082e-02, 8.5897e-03, 5.7944e-04, 3.72054e-05, 0.0, 0.0),
    12: (-50.0, -1.61625e-02, -3.31467e-03, 1.31466e-03, -1.47245e-04, 5.87104e-06, -2.20312e-07),
    13: (-4.057565, -1.92853e-02, 1.1962e-03, 1.57163e-04, -5.87689e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
