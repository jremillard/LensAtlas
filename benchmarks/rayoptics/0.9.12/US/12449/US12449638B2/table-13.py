"""US12449638B2/table-13: miniature camera lens, 6 elements, 4.361 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 4.361 / 2.05
HALF_FIELD = 31.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.049, None),  # 1: stop
    (1.951, 1.187, (1.5444, 55.82)),
    (-12.565, 0.034, None),
    (-1134.247, 0.167, (1.6701, 19.39)),
    (6.007, 0.281, None),  # 5
    (-364.409, 0.144, (1.5444, 55.82)),
    (5.829, 0.371, None),
    (21.464, 0.252, (1.5876, 29.04)),
    (-8.451, 1.036, None),
    (5.733, 0.52, (1.661, 20.53)),  # 10
    (9.498, 0.562, None),
    (-4.34, 0.25, (1.5346, 55.69)),
    (41.376, 0.073, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.15, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.35301, -4.4276e-04, 4.0844e-02, -2.193e-01, 7.0198e-01, -1.3814e+00, 1.6901e+00, -1.2536e+00, 5.1613e-01, -9.0513e-02),
    3: (59.15, 9.6721e-02, -7.9506e-01, 4.7537e+00, -1.8673e+01, 4.673e+01, -7.307e+01, 6.8925e+01, -3.5845e+01, 7.8907e+00),
    4: (5000.0, 8.6097e-02, -7.0225e-01, 4.4304e+00, -1.8318e+01, 4.7976e+01, -7.7759e+01, 7.5429e+01, -4.0114e+01, 8.9942e+00),
    5: (19.192, 5.1987e-02, -4.4394e-01, 3.6e+00, -1.6351e+01, 4.5353e+01, -7.7402e+01, 7.9408e+01, -4.4971e+01, 1.0811e+01),
    6: (30000.0, 9.3517e-02, -3.173e-01, 2.4385e+00, -8.844e+00, 1.8775e+01, -2.4353e+01, 1.9011e+01, -8.1881e+00, 1.491e+00),
    7: (-13.872, 6.3882e-03, 3.207e-01, -1.462e+00, 5.3488e+00, -1.3411e+01, 2.1239e+01, -2.028e+01, 1.0663e+01, -2.3751e+00),
    8: (395.89, -2.0756e-01, 6.1525e-01, -3.1203e+00, 9.9275e+00, -2.0483e+01, 2.6975e+01, -2.1954e+01, 1.0041e+01, -1.9736e+00),
    9: (-266.73, -1.7632e-01, 1.42e-01, -2.3774e-01, 1.2559e-01, 3.9251e-01, -1.045e+00, 1.1349e+00, -6.1688e-01, 1.4038e-01),
    10: (-76.982, -2.2197e-02, -7.9937e-03, -1.2598e-03, 1.3259e-03, -9.2913e-04, 7.2043e-04, -2.5711e-04, 4.1529e-05, -2.5428e-06),
    11: (-78.175, -9.1908e-02, 1.0143e-01, -1.0052e-01, 6.3274e-02, -2.5457e-02, 6.4828e-03, -1.0043e-03, 8.6187e-05, -3.1402e-06),
    12: (-13.44, -2.949e-01, 3.3072e-01, -2.5187e-01, 1.3453e-01, -4.8313e-02, 1.115e-02, -1.5702e-03, 1.2242e-04, -4.045e-06),
    13: (213.55, 1.4143e-03, -3.9592e-02, 3.7584e-02, -1.8058e-02, 5.1874e-03, -9.3353e-04, 1.0289e-04, -6.3486e-06, 1.6848e-07),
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
