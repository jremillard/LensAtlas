"""US8953256B2/embodiment-7: miniature camera lens, 5 elements, 4.027 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.027 / 2.25
HALF_FIELD = 35.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.754, 0.62, (1.5094, 55.87)),  # 1
    (-4.905, 0.098, None),  # 2: stop
    (-2.135, 0.28, (1.6355, 23.91)),
    (-317.746, 0.098, None),
    (1.348, 0.28, (1.6355, 23.91)),  # 5
    (1.552, 0.672, None),
    (-2.71, 0.734, (1.5346, 56.16)),
    (-0.983, 0.072, None),
    (-14.519, 0.662, (1.5094, 55.87)),
    (1.357, 0.3, None),  # 10
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.87, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.009, -5.811e-02, 2.325e-02, -1.5e-01, 1.695e-01, -1.609e-01, 4.598e-02, 2.857e-03),
    2: (0.0, 2.422e-02, -7.971e-02, 5.86e-02, -6.507e-02, 2.683e-02, 3.317e-02, -2.947e-02),
    3: (0.0, 2.991e-01, -3.516e-01, 3.136e-01, 7.415e-02, -4.539e-01, 4.771e-01, -1.827e-01),
    4: (0.0, 1.361e-03, 1.146e-02, 1.814e-02, -1.785e-02, 7.247e-02, -4.96e-02, -9.621e-03),
    5: (0.0, -3.053e-01, 1.154e-01, -3.447e-01, 4.95e-01, -2.564e-01, 2.948e-02, -3.599e-03),
    6: (0.0, -1.388e-02, -2.703e-01, 2.229e-01, 2.37e-02, -9.698e-02, 3.836e-02, -4.698e-03),
    7: (0.0, 2.672e-02, 7.487e-03, -3.182e-02, 1.367e-01, -1.825e-01, 1.07e-01, -2.583e-02),
    8: (-0.6262, 2.652e-01, -1.904e-01, 1.494e-01, -3.415e-02, 5.199e-04, -2.268e-03, 9.359e-04),
    9: (0.0, -5.757e-02, 9.569e-03, 1.921e-02, -1.111e-02, 2.512e-03, -2.319e-04, 2.393e-06),
    10: (-8.393, -8.762e-02, 4.787e-02, -2.236e-02, 7.198e-03, -1.491e-03, 1.763e-04, -9.003e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 4: 7}  # number: front surface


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
