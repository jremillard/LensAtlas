"""US11372213B2/embodiment-1: miniature camera lens, 5 elements, 3.159 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.159 / 2.2
HALF_FIELD = 38.001

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.119, None),  # 1: stop
    (1.497, 0.464, (1.5439, 55.95)),
    (8.291, 0.043, None),
    (4.633, 0.244, (1.651, 21.49)),
    (2.756, 0.305, None),  # 5
    (3.927, 0.327, (1.651, 21.49)),
    (2.473, 0.144, None),
    (-6.851, 0.79, (1.5439, 55.95)),
    (-0.921, 0.288, None),
    (10.22, 0.409, (1.5352, 56.12)),  # 10
    (0.928, 0.43, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0223129, -1.03194e-02, -2.0662e-02, -6.93726e-01, 2.8328e+00, -4.64274e+00, 1.69424e+00, 9.35154e-01),
    3: (-85.8503, -5.62879e-01, 1.31593e+00, 1.63951e+00, -1.3142e+01, 1.98531e+01, -1.04284e+01, 1.17706e+00),
    4: (9.61592, -6.52941e-01, 1.68509e+00, 2.61717e+00, -1.74623e+01, 2.56712e+01, -1.16218e+01, -5.36318e-01),
    5: (0.919844, -2.95605e-01, 4.33726e-01, 3.67286e+00, -1.45075e+01, 2.12329e+01, -1.11985e+01, 3.41155e-01),
    6: (0.590693, -5.25082e-01, 4.15099e-01, -1.73689e+00, 8.42999e+00, -2.03172e+01, 2.42869e+01, -1.11642e+01),
    7: (4.31478, -3.63203e-01, -1.63326e-01, 8.70973e-01, -1.14249e+00, 4.07853e-01, 4.15445e-01, -3.15594e-01),
    8: (12.1539, 1.2938e-01, -5.42972e-01, 1.09461e+00, -1.13757e+00, 6.38098e-01, -1.40127e-01, -1.07748e-02),
    9: (-4.90461, -3.26853e-01, 5.17937e-01, -7.89712e-01, 9.59166e-01, -7.19451e-01, 3.11897e-01, -5.84683e-02),
    10: (-39.8543, -3.31524e-01, 6.19532e-02, 1.8877e-01, -2.23274e-01, 1.0187e-01, -1.70228e-02, 2.62143e-04),
    11: (-5.04832, -2.32147e-01, 1.7446e-01, -9.31801e-02, 3.12332e-02, -6.37483e-03, 7.18408e-04, -3.38726e-05),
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
