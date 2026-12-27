"""US12105266B2/embodiment-4: miniature camera lens, 6 elements, 3.525 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.525 / 1.8
HALF_FIELD = 41.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.244, None),  # 1: stop
    (1.32, 0.546, (1.5267, 76.6)),
    (3.608, 0.124, None),
    (6.838, 0.2, (1.67, 19.39)),
    (4.488, 0.237, None),  # 5
    (11.136, 0.231, (1.5444, 55.82)),
    (9.665, 0.182, None),
    (4.103, 0.24, (1.6153, 25.94)),
    (2.959, 0.305, None),
    (5.266, 0.631, (1.5444, 55.82)),  # 10
    (-1.54, 0.265, None),
    (-4.195, 0.347, (1.5346, 55.69)),
    (1.378, 0.283, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.489, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.53433, 1.5561e-02, 1.7202e-01, -9.6502e-01, 3.559e+00, -8.2173e+00, 1.1975e+01, -1.0746e+01, 5.4097e+00, -1.1832e+00),
    3: (12.394, -8.3018e-02, 1.2479e-03, -3.2291e-01, 1.7194e+00, -6.1794e+00, 1.3402e+01, -1.7288e+01, 1.2186e+01, -3.648e+00),
    4: (46.78, -1.053e-01, 9.9618e-02, -1.9979e-01, 1.1065e+00, -3.5995e+00, 7.7838e+00, -1.0497e+01, 8.0613e+00, -2.6714e+00),
    5: (-8.3991, -5.7129e-02, 6.6111e-01, -5.6974e+00, 3.4549e+01, -1.2593e+02, 2.8279e+02, -3.8082e+02, 2.8168e+02, -8.744e+01),
    6: (-118.62, -1.6066e-01, 4.7975e-01, -3.459e+00, 1.3658e+01, -3.6629e+01, 6.3416e+01, -6.6763e+01, 3.7396e+01, -7.5968e+00),
    7: (-251.16, -2.1571e-01, 4.699e-01, -1.2931e+00, 1.1733e+00, 1.8288e+00, -7.796e+00, 1.1475e+01, -8.319e+00, 2.5591e+00),
    8: (-296.26, -9.6238e-02, -1.4242e+00, 7.446e+00, -2.2422e+01, 4.3315e+01, -5.4126e+01, 4.2123e+01, -1.8487e+01, 3.4794e+00),
    9: (-79.93, -1.5056e-01, -4.2381e-01, 1.5652e+00, -2.9099e+00, 3.3346e+00, -2.3058e+00, 9.2672e-01, -1.9822e-01, 1.7292e-02),
    10: (-5.3043, -9.894e-03, -6.379e-02, 6.4131e-02, -3.202e-02, -8.0988e-03, 1.4728e-02, -5.7795e-03, 9.7786e-04, -6.2647e-05),
    11: (-4.2602, 1.0534e-01, -1.9724e-01, 3.2036e-01, -2.7669e-01, 1.3525e-01, -3.9492e-02, 6.8368e-03, -6.4695e-04, 2.5768e-05),
    12: (-0.13984, -3.3887e-01, 2.7239e-01, -1.0232e-01, 2.6975e-02, -7.1146e-03, 1.7793e-03, -3.0399e-04, 2.8559e-05, -1.1088e-06),
    13: (-9.2247, -2.2122e-01, 1.9853e-01, -1.2797e-01, 5.7031e-02, -1.7397e-02, 3.4973e-03, -4.3933e-04, 3.1226e-05, -9.5896e-07),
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
