"""US9638898B2/embodiment-3: miniature camera lens, 5 elements, 4.073 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 4.073 / 2.4
HALF_FIELD = 35.068

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.13, None),  # 1: stop
    (2.17467, 0.602, (1.535, 56.16)),
    (-6.92385, 0.0235, None),
    (4.00254, 0.2874, (1.614, 25.577)),
    (1.56802, 0.397, None),  # 5
    (6.60849, 0.4259, (1.535, 56.16)),
    (-197.973, 0.5703, None),
    (3.7303, 0.5753, (1.535, 56.16)),
    (2.5658, 0.2925, None),
    (1.1317, 0.6042, (1.535, 56.16)),  # 10
    (1.0732, 0.31, None),
    (0.0, 0.3, (1.517, 64.198)),
    (0.0, 0.6559, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.275e-02, -5.843e-04, -2.539e-02, -1.798e-03, 0.0, 0.0, 0.0),
    3: (0.0, 2.199e-02, -8.795e-02, 5.423e-02, -1.989e-02, 0.0, 0.0, 0.0),
    4: (0.0, -6.964e-02, 1.447e-02, -3.991e-03, 1.284e-02, 0.0, 0.0, 0.0),
    5: (0.0, -1.369e-01, 8.867e-02, -7.082e-02, 2.302e-02, 0.0, 0.0, 0.0),
    6: (0.0, -4.238e-02, 1.425e-02, -7.989e-03, 2.17e-03, 2.933e-03, 3.166e-03, -1.031e-03),
    7: (0.0, -5.406e-02, -3.648e-02, 3.714e-02, -4.356e-03, -9.307e-03, 5.989e-03, 1.21e-03),
    8: (0.0, 1.986e-02, -7.393e-02, 3.961e-02, -2.114e-02, 4.328e-03, 0.0, 0.0),
    9: (-49.87, 4.32e-02, -3.016e-02, 3.442e-03, -8.343e-04, 0.0, 0.0, 0.0),
    10: (-5.644, -9.994e-02, -8.475e-03, 1.463e-02, -8.973e-04, -8.734e-04, -1.346e-04, 5.922e-05),
    11: (-3.842, -9.005e-02, 1.979e-02, -3.244e-03, 3.793e-04, -9.497e-06, -8.528e-06, 9.805e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
