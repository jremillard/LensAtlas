"""US12061320B2/embodiment-2: miniature camera lens, 9 elements, 7.797 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 7.797 / 1.9
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.478, None),  # 1: stop
    (4.076, 0.513, (1.5444, 55.82)),
    (5.358, 0.367, None),
    (6.879, 0.4, (1.5346, 55.69)),
    (5.365, 0.1, None),  # 5
    (5.929, 0.4, (1.67, 19.39)),
    (7.572, 0.12, None),
    (26.201, 0.4, (1.67, 19.39)),
    (6.62, 0.225, None),
    (3.696, 1.8, (1.5444, 55.82)),  # 10
    (-12.963, 0.827, None),
    (-8.27, 0.55, (1.5661, 37.71)),
    (-18.4, 0.1, None),
    (4.828, 0.5, (1.6153, 25.94)),
    (4.577, 0.479, None),  # 15
    (4.08, 0.604, (1.5346, 55.69)),
    (9.799, 1.09, None),
    (-53.209, 0.537, (1.5346, 55.69)),
    (3.59, 0.365, None),
    (0.0, 0.31, (1.5168, 64.17)),  # 20
    (0.0, 0.789, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.56445, 8.6542e-04, -9.4693e-04, 1.6339e-04, -1.6268e-05, 1.0788e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-16.336, 1.2737e-02, -5.6967e-03, 7.0901e-04, -3.5702e-05, 7.5365e-07, 0.0, 0.0, 0.0, 0.0),
    4: (-39.88, 9.1115e-03, -2.9816e-03, -2.2738e-03, 7.2876e-04, -5.9509e-05, 0.0, 0.0, 0.0, 0.0),
    5: (-52.387, -1.4172e-02, 1.3126e-02, -7.2037e-03, 1.4925e-03, -1.0887e-04, 0.0, 0.0, 0.0, 0.0),
    6: (-52.946, -2.9587e-02, 1.4852e-02, -4.5572e-03, 6.4702e-04, -4.0505e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-51.307, 2.708e-03, -1.0008e-02, 1.9337e-03, -3.3727e-05, -6.8967e-05, 1.8426e-05, -2.4809e-06, 1.6883e-07, -4.7346e-09),
    8: (61.601, 1.0653e-02, -1.6286e-02, 3.4601e-03, -2.3159e-04, -1.5552e-06, 0.0, 0.0, 0.0, 0.0),
    9: (4.4632, -1.5281e-02, -1.7434e-03, 9.5735e-04, -1.4236e-04, 6.2023e-06, 0.0, 0.0, 0.0, 0.0),
    10: (-8.7431, 5.7274e-03, -9.0137e-04, 7.3662e-05, -1.7288e-05, 1.5259e-06, 0.0, 0.0, 0.0, 0.0),
    11: (-86.036, -5.6264e-03, 1.2188e-03, -2.6355e-04, 1.4379e-05, 5.6731e-07, 0.0, 0.0, 0.0, 0.0),
    12: (-86.32, -1.4213e-02, 4.6794e-03, -1.3247e-03, 2.0759e-04, -1.3914e-05, 2.9114e-07, 0.0, 0.0, 0.0),
    13: (33.536, -1.9783e-02, 9.0691e-03, -2.826e-03, 4.7729e-04, -3.9875e-05, 1.2942e-06, 0.0, 0.0, 0.0),
    14: (-23.087, -2.1625e-02, 5.8259e-03, -1.5474e-03, 1.5732e-04, -5.1261e-06, 0.0, 0.0, 0.0, 0.0),
    15: (-5.4333, -3.1393e-02, 7.0388e-03, -1.2972e-03, 1.2261e-04, -4.0835e-06, 0.0, 0.0, 0.0, 0.0),
    16: (-1.8373, -6.8106e-03, -4.3251e-04, -9.9337e-05, 1.3722e-05, -6.3521e-07, 0.0, 0.0, 0.0, 0.0),
    17: (0.62612, 1.4639e-02, -3.7508e-03, 3.4374e-04, -1.4433e-05, 2.2457e-07, 0.0, 0.0, 0.0, 0.0),
    18: (26.411, -2.5211e-02, 3.6959e-03, -9.1484e-05, -4.967e-05, 1.0114e-05, -9.797e-07, 5.2173e-08, -1.4582e-09, 1.6724e-11),
    19: (-2.0943, -2.8834e-02, 5.4445e-03, -7.6275e-04, 7.8292e-05, -5.8142e-06, 3.0065e-07, -1.0166e-08, 2.0081e-10, -1.7506e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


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
