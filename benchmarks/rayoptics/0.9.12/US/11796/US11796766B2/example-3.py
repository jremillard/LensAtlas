"""US11796766B2/example-3: miniature camera lens, 7 elements, 4.9 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 4.9 / 1.7
HALF_FIELD = 38.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.435, None),  # 1: stop
    (2.2617, 0.7274, (1.5445, 55.98)),
    (5.3795, 0.1796, None),
    (3.6532, 0.272, (1.6709, 19.48)),
    (2.8619, 0.3243, None),  # 5
    (5.6975, 0.6303, (1.5445, 55.98)),
    (-12.9039, 0.3866, None),
    (-1.484, 0.4, (1.6612, 20.37)),
    (-2.2216, 0.0559, None),
    (1.9158, 0.4706, (1.5445, 55.98)),  # 10
    (2.5525, 0.5688, None),
    (9.1813, 0.48, (1.5348, 55.66)),
    (-17.4581, 0.0599, None),
    (3.8367, 0.4926, (1.5348, 55.66)),
    (1.6781, 0.2371, None),  # 15
    (0.0, 0.21, (1.563, 51.3)),
    (0.0, 0.7757, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -4.50982e-03, 8.96388e-03, -1.35393e-02, 8.27768e-03, -2.58367e-03, 8.30965e-05, 0.0, 0.0, 0.0),
    3: (0.0, -4.2461e-02, 1.05408e-03, 1.20439e-02, -1.50096e-02, 6.24365e-03, -9.6932e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.09811e-01, 2.51846e-03, 4.53984e-02, -3.64719e-02, 1.41098e-02, -1.97978e-03, 0.0, 0.0, 0.0),
    5: (0.164513, -9.87668e-02, 7.73981e-03, 1.67578e-02, -5.19413e-03, -1.78655e-03, 1.17603e-03, 0.0, 0.0, 0.0),
    6: (0.0, -2.21303e-02, -2.08537e-02, -2.07184e-03, 4.01165e-03, -6.89583e-03, 2.64817e-03, 0.0, 0.0, 0.0),
    7: (0.0, -6.22316e-03, -3.54172e-02, 2.9011e-02, -2.59564e-02, 1.02339e-02, -1.29921e-03, 0.0, 0.0, 0.0),
    8: (-0.943592, 9.10504e-02, -1.26755e-01, 1.12307e-01, -4.35073e-02, 3.27665e-03, 2.52489e-03, -5.51209e-04, 0.0, 0.0),
    9: (0.0, -1.62359e-02, 1.86572e-02, -9.76528e-03, 1.52277e-02, -7.78604e-03, 1.5051e-03, -7.32454e-05, 0.0, 0.0),
    10: (-3.26097, -9.40186e-02, 9.18402e-02, -9.12871e-02, 6.46391e-02, -3.21445e-02, 1.071e-02, -2.26157e-03, 2.69515e-04, -1.35719e-05),
    11: (0.0, -4.53718e-02, 3.36853e-03, -4.98738e-03, 3.36269e-03, -1.35374e-03, 3.30495e-04, -5.05055e-05, 4.58604e-06, -1.90887e-07),
    12: (0.0, 6.29581e-03, -1.82959e-02, 3.15951e-03, -2.34942e-04, 1.17911e-05, -1.05134e-07, 1.01375e-08, 2.95151e-10, -4.12116e-10),
    13: (0.0, 1.27788e-01, -9.20581e-02, 3.79155e-02, -1.13854e-02, 2.45544e-03, -3.64082e-04, 3.46286e-05, -1.8766e-06, 4.37855e-08),
    14: (0.0, -6.20042e-02, 1.09993e-02, -1.86557e-03, 2.36367e-04, -1.8546e-05, 8.12435e-07, -1.20139e-08, 1.97982e-10, -4.06314e-11),
    15: (-6.64629, -5.84041e-02, 2.26057e-02, -9.18094e-03, 2.77137e-03, -5.70063e-04, 7.70484e-05, -6.46076e-06, 3.01701e-07, -5.95676e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
