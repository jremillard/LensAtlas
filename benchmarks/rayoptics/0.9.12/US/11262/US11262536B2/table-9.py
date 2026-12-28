"""US11262536B2/table-9: miniature camera lens, 6 elements, 4.748 mm, f/1.75. RayOptics 0.9.12.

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
EPD = 4.748 / 1.75
HALF_FIELD = 39.705

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.484, None),  # 1: stop
    (2.135, 0.705, (1.5444, 55.82)),
    (8.449, 0.1, None),
    (2.539, 0.257, (1.67, 19.39)),
    (2.153, 0.386, None),  # 5
    (-103.991, 1.152, (1.5444, 55.82)),
    (-1.654, 0.086, None),
    (-1.404, 0.252, (1.6449, 22.54)),
    (-4.748, 0.4, None),
    (8.554, 0.725, (1.64, 23.54)),  # 10
    (-3.865, 0.388, None),
    (-14.065, 0.447, (1.5444, 55.82)),
    (1.639, 0.338, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.423, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.00773152, -7.46754e-03, 3.52272e-02, -6.30318e-02, 7.74932e-02, -6.0481e-02, 2.98646e-02, -8.7348e-03, 1.38644e-03, -9.4476e-05),
    3: (6.53092, -3.83244e-02, 9.47474e-02, -2.06154e-01, 3.42855e-01, -3.79339e-01, 2.66831e-01, -1.13816e-01, 2.66751e-02, -2.6248e-03),
    4: (2.64398, -8.41889e-02, 8.64199e-02, -3.34638e-01, 7.67983e-01, -1.10765e+00, 9.79266e-01, -5.2463e-01, 1.57385e-01, -2.06514e-02),
    5: (1.90851, -4.90917e-02, 2.25897e-02, -2.52979e-01, 7.5073e-01, -1.22642e+00, 1.15474e+00, -6.36269e-01, 1.92519e-01, -2.59688e-02),
    6: (-996.444, 1.15779e-02, -7.35746e-02, 3.45126e-01, -9.86956e-01, 1.77017e+00, -1.97971e+00, 1.33714e+00, -4.97484e-01, 7.77748e-02),
    7: (-12.1769, -5.97159e-02, 1.67987e-01, -6.08597e-02, -3.25903e-01, 7.06558e-01, -7.08978e-01, 3.92774e-01, -1.15318e-01, 1.39363e-02),
    8: (-10.6454, -7.68289e-02, 1.89408e-01, -2.14911e-01, 1.74723e-01, -1.18413e-01, 6.36752e-02, -2.37104e-02, 5.30651e-03, -6.25086e-04),
    9: (-116.84, -7.93505e-02, 3.27608e-02, 2.10145e-02, -4.62005e-02, 3.40764e-02, -1.23952e-02, 2.2896e-03, -1.87046e-04, 3.10966e-06),
    10: (-224.116, 3.04341e-02, -8.31506e-02, 8.5215e-02, -6.18249e-02, 2.82969e-02, -8.17683e-03, 1.42991e-03, -1.3538e-04, 5.31721e-06),
    11: (-44.0337, 4.69886e-02, -5.59287e-02, 4.12478e-02, -2.28949e-02, 8.42658e-03, -1.98651e-03, 2.88787e-04, -2.35875e-05, 8.25753e-07),
    12: (7.56333, -1.05786e-01, 3.19809e-02, -6.69491e-03, 2.06888e-03, -5.56827e-04, 8.95569e-05, -8.13668e-06, 3.91329e-07, -7.82931e-09),
    13: (-8.4732, -7.25185e-02, 2.78355e-02, -9.30956e-03, 2.33164e-03, -4.07009e-04, 4.68059e-05, -3.33656e-06, 1.32724e-07, -2.23731e-09),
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
