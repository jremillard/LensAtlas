"""US11002943B2/example-1: miniature camera lens, 7 elements, 3.685 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 3.685 / 2.04
HALF_FIELD = 40.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.30380276, 0.4873118, (1.546, 56.114)),  # 1
    (4.10661787, 0.02, None),
    (3.13219869, 0.15, (1.669, 20.353)),
    (1.99733595, 0.1652259, None),  # 4: stop
    (3.1434573, 0.2269519, (1.546, 56.114)),  # 5
    (5.17017622, 0.2383823, None),
    (-18.619397, 0.2512803, (1.546, 56.114)),
    (-13.597043, 0.242844, None),
    (-3.8728179, 0.23, (1.658, 21.494)),
    (-6.4514212, 0.1738361, None),  # 10
    (3.37627601, 0.3819845, (1.658, 21.494)),
    (3.69563051, 0.2187456, None),
    (1.64903762, 0.4758711, (1.537, 55.711)),
    (1.23703219, 0.1960644, None),
    (0.0, 0.11, (1.519, 64.197)),  # 15
    (0.0, 0.6315021, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.04855, -1.04e-02, 7.9678e-02, -4.4646e-01, 1.099882e+00, -1.60116e+00, 1.122811e+00, -3.3899e-01, 0.0),
    2: (-11.0924, -1.2752e-01, 1.67469e-01, 1.10923e-01, -1.28207e+00, 2.595792e+00, -2.35953e+00, 8.04002e-01, 0.0),
    3: (-1.78612, -1.5851e-01, 3.72646e-01, -4.1814e-01, 5.73916e-01, -8.8442e-01, 1.331314e+00, -8.0599e-01, 0.0),
    4: (0.5857, -6.147e-02, 1.50875e-01, 4.9867e-02, -7.429e-02, -5.6511e-01, 2.092798e+00, -1.36903e+00, 0.0),
    5: (3.760167, -1.0504e-01, 1.75441e-01, -1.2896e+00, 5.059804e+00, -1.08279e+01, 1.259218e+01, -5.43044e+00, 0.0),
    6: (0.084295, -7.194e-02, -2.894e-02, 1.70897e-01, -9.4476e-01, 3.211016e+00, -4.65595e+00, 3.037354e+00, 0.0),
    7: (0.00000000545, -1.4415e-01, -1.3498e-01, 1.06142e-01, -2.3108e-01, 6.96801e-01, -5.8859e-01, 1.53297e-01, 0.0),
    8: (-0.0000000052, -1.0523e-01, -5.764e-02, -2.7895e-01, 5.81635e-01, -3.4032e-01, 7.4355e-02, -4.28e-03, 0.0),
    9: (-0.32032, -9.812e-02, 2.88941e-01, -1.04554e+00, 1.187968e+00, -4.4999e-01, -9.128e-02, 6.2806e-02, 0.0),
    10: (8.754232, -1.5044e-01, 2.0833e-01, -4.6969e-01, 5.43726e-01, -2.9268e-01, 7.2698e-02, -6.79e-03, 0.0),
    11: (-50.0, 1.23875e-01, -5.262e-01, 6.71582e-01, -5.4174e-01, 2.52604e-01, -6.038e-02, 5.742e-03, 0.0),
    12: (-34.5841, 4.6016e-02, -2.6854e-01, 3.01454e-01, -1.998e-01, 7.6707e-02, -1.561e-02, 1.299e-03, 0.0),
    13: (-0.95155, -4.722e-01, 1.87431e-01, -7.25e-03, -1.893e-02, 7.221e-03, -1.24e-03, 1.06e-04, -3.7e-06),
    14: (-1.03036, -4.3108e-01, 2.75378e-01, -1.3928e-01, 5.0665e-02, -1.212e-02, 1.769e-03, -1.4e-04, 4.72e-06),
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
