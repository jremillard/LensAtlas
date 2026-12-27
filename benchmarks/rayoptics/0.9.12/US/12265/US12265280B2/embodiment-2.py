"""US12265280B2/embodiment-2: miniature camera lens, 7 elements, 6.392 mm, f/1.79. RayOptics
0.9.12.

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
EPD = 6.392 / 1.79
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.813, None),  # 1: stop
    (2.255, 1.054, (1.512, 75.63)),
    (6.929, 0.165, None),
    (8.277, 0.236, (1.67, 19.39)),
    (5.54, 0.448, None),  # 5
    (-185.808, 0.237, (1.661, 20.53)),
    (39.357, 0.126, None),
    (19.623, 0.347, (1.5346, 55.69)),
    (39.246, 0.626, None),
    (5.487, 0.383, (1.5661, 37.71)),  # 10
    (6.442, 0.588, None),
    (3.591, 0.51, (1.5444, 55.82)),
    (19.973, 0.928, None),
    (-2.157, 0.422, (1.5346, 55.69)),
    (-161.59, 0.305, None),  # 15
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.515, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.74562, 5.8332e-03, 8.861e-03, -1.5938e-02, 2.012e-02, -1.5634e-02, 7.5874e-03, -2.234e-03, 3.6475e-04, -2.5376e-05),
    3: (-68.418, 1.4994e-02, -1.2948e-02, 7.8524e-03, -8.538e-04, -2.8164e-03, 2.4914e-03, -1.0089e-03, 2.0882e-04, -1.8051e-05),
    4: (21.824, -1.578e-02, 9.0921e-03, -1.9619e-04, 2.1947e-03, -5.2357e-03, 4.8444e-03, -2.3314e-03, 5.9529e-04, -6.4155e-05),
    5: (10.892, -7.4794e-03, 1.3189e-02, -1.6097e-02, 3.4891e-02, -4.6185e-02, 3.6604e-02, -1.7065e-02, 4.3412e-03, -4.5705e-04),
    6: (6.5713, -2.3918e-02, -1.162e-02, 9.7011e-03, -7.3189e-03, 4.3952e-03, -3.7562e-03, 2.8481e-03, -1.0178e-03, 1.3133e-04),
    7: (18.085, -3.6885e-02, 1.6443e-02, -3.9219e-02, 4.6635e-02, -3.4195e-02, 1.4713e-02, -2.8346e-03, 3.5067e-05, 3.7899e-05),
    8: (100.67, -5.7544e-02, 6.0674e-02, -1.1012e-01, 1.3029e-01, -1.0373e-01, 5.3146e-02, -1.6242e-02, 2.6766e-03, -1.8322e-04),
    9: (94.906, -5.1473e-02, 4.29e-02, -5.4165e-02, 4.8316e-02, -3.0383e-02, 1.2806e-02, -3.376e-03, 5.0186e-04, -3.1978e-05),
    10: (2.9578, -7.3629e-02, 4.4316e-02, -4.4227e-02, 3.4857e-02, -1.9097e-02, 6.5974e-03, -1.3737e-03, 1.572e-04, -7.5443e-06),
    11: (0.082412, -8.6013e-02, 4.0113e-02, -2.7029e-02, 1.5565e-02, -6.2684e-03, 1.5657e-03, -2.269e-04, 1.7459e-05, -5.5263e-07),
    12: (-1.8385, -1.499e-02, -3.2694e-03, -6.7753e-04, 1.5916e-04, 1.8453e-05, -6.2404e-06, 5.7227e-07, -2.327e-08, 3.6298e-10),
    13: (0.80298, 2.2156e-02, -9.2019e-03, -4.2062e-04, 6.5613e-04, -1.4884e-04, 1.7644e-05, -1.2079e-06, 4.4953e-08, -7.0059e-10),
    14: (-2.1827, -1.3409e-02, 4.7075e-03, -3.7488e-04, -5.0144e-06, 2.8576e-06, -2.1756e-07, 8.1731e-09, -1.5899e-10, 1.2792e-12),
    15: (-197.84, -1.9465e-02, 5.376e-03, -1.0691e-03, 1.254e-04, -8.6388e-06, 3.5519e-07, -8.513e-09, 1.0823e-10, -5.5101e-13),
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
