"""US11262540B2/embodiment-5: miniature camera lens, 8 elements, 5.52 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 5.52 / 1.8
HALF_FIELD = 22.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.325, 0.816, (1.545, 56.1)),  # 1
    (6.32, 0.535, None),
    (0.0, -0.205, None),  # 3: stop
    (2.873, 0.575, (1.545, 56.1)),
    (13.813, 0.03, None),  # 5
    (4.66, 0.16, (1.669, 19.5)),
    (2.733, 0.186, None),
    (5.323, 0.359, (1.639, 23.5)),
    (2.689, 0.609, None),
    (7.094, 0.208, (1.639, 23.5)),  # 10
    (7.835, 0.199, None),
    (58.599, 0.406, (1.672, 18.8)),
    (-58.673, 0.375, None),
    (1.514, 0.325, (1.544, 55.9)),
    (1.314, 0.366, None),  # 15
    (142.857, 0.761, (1.688, 18.7)),
    (3.511, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.107, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.39245, 1.1932e-04, 8.0959e-04, -8.6902e-04, 1.906e-04, 6.8738e-05, -1.3004e-05, 0.0, 0.0, 0.0),
    2: (-1.9478, 3.9517e-03, -1.3133e-02, 7.1284e-03, -1.25e-03, 4.7403e-05, 0.0, 0.0, 0.0, 0.0),
    4: (0.4307, 2.4226e-02, -2.2118e-02, -1.0389e-03, 9.3825e-03, -3.5364e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-75.158, 3.0236e-02, -3.8967e-02, 6.4043e-02, -6.6288e-02, 3.0402e-02, -5.3697e-03, 0.0, 0.0, 0.0),
    6: (-10.444, -1.2099e-01, 2.3049e-01, -1.8703e-01, 8.6067e-02, -3.4271e-02, 1.4229e-02, -3.0092e-03, 0.0, 0.0),
    7: (-8.5708, -8.2592e-02, 2.4203e-01, -2.1529e-01, 9.0817e-02, 7.0803e-04, -6.9636e-03, 0.0, 0.0, 0.0),
    8: (-9.5921, -1.319e-02, 2.8986e-02, -8.0123e-02, 1.0982e-01, -5.6748e-02, 1.1499e-02, 0.0, 0.0, 0.0),
    9: (2.0205, -3.6618e-02, -2.7624e-02, 5.8477e-03, -1.5558e-02, 5.5312e-02, -5.3705e-02, 1.629e-02, 0.0, 0.0),
    10: (0.75969, -1.7908e-01, 3.0368e-01, -6.4496e-01, 7.1197e-01, -4.5868e-01, 1.5422e-01, -2.1553e-02, 0.0, 0.0),
    11: (-90.0, -1.9711e-01, 4.3135e-01, -6.7619e-01, 6.5792e-01, -3.8918e-01, 1.2723e-01, -1.7366e-02, 0.0, 0.0),
    12: (50.0, -1.0436e-01, 2.0625e-01, -1.4579e-01, 5.7647e-02, -1.2967e-02, 1.5208e-03, -7.8767e-05, 0.0, 0.0),
    13: (90.0, -1.063e-01, 1.1738e-01, -5.0056e-02, 5.5756e-03, 4.4246e-03, -1.7704e-03, 1.82e-04, 0.0, 0.0),
    14: (-4.2671, -1.836e-01, 9.1247e-02, -9.0141e-02, 7.8925e-02, -3.686e-02, 8.33e-03, -7.2271e-04, 0.0, 0.0),
    15: (-1.6654, -3.6624e-01, 4.0388e-01, -3.8209e-01, 2.4788e-01, -1.0099e-01, 2.4104e-02, -2.9506e-03, 1.0127e-04, 7.9184e-06),
    16: (18.959, -3.4287e-01, 6.3805e-01, -6.3537e-01, 3.9994e-01, -1.6456e-01, 4.3847e-02, -7.2748e-03, 6.8359e-04, -2.7833e-05),
    17: (-54.326, -4.2527e-01, 6.3437e-01, -5.1373e-01, 2.6524e-01, -9.0825e-02, 2.0541e-02, -2.948e-03, 2.4309e-04, -8.7658e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
