"""US11262536B2/table-5: miniature camera lens, 6 elements, 4.848 mm, f/1.75. RayOptics 0.9.12.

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
EPD = 4.848 / 1.75
HALF_FIELD = 39.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.464, None),  # 1: stop
    (2.05, 0.892, (1.5444, 55.82)),
    (6.259, 0.09, None),
    (5.114, 0.255, (1.67, 19.39)),
    (4.269, 0.504, None),  # 5
    (-11.305, 0.609, (1.5444, 55.82)),
    (-1.864, 0.101, None),
    (-2.137, 0.26, (1.6449, 22.54)),
    (-88.559, 0.397, None),
    (3.303, 0.726, (1.64, 23.54)),  # 10
    (-603.699, 0.708, None),
    (-5.318, 0.49, (1.5444, 55.82)),
    (3.493, 0.338, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.272, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.335352, -2.80354e-03, 2.48362e-02, -5.63287e-02, 7.33405e-02, -5.90423e-02, 2.91186e-02, -8.78978e-03, 1.4788e-03, -1.12165e-04),
    3: (-19.7822, -6.20933e-02, 8.05367e-02, -1.9153e-01, 3.40539e-01, -3.83313e-01, 2.66907e-01, -1.13015e-01, 2.68792e-02, -2.77865e-03),
    4: (12.9683, -9.27665e-02, 1.14051e-01, -3.27178e-01, 7.70456e-01, -1.1081e+00, 9.78754e-01, -5.24677e-01, 1.57455e-01, -2.04048e-02),
    5: (8.60291, -3.57671e-02, 7.51925e-02, -2.72976e-01, 7.62465e-01, -1.21877e+00, 1.15402e+00, -6.39669e-01, 1.90593e-01, -2.31239e-02),
    6: (72.0919, -3.13121e-02, -3.38234e-02, 2.9158e-01, -9.70767e-01, 1.77914e+00, -1.9807e+00, 1.33267e+00, -4.98859e-01, 7.98091e-02),
    7: (-14.8647, -1.16133e-01, 1.61201e-01, -6.35223e-02, -3.2459e-01, 7.08282e-01, -7.08825e-01, 3.92146e-01, -1.15627e-01, 1.41887e-02),
    8: (-19.7585, -1.05882e-01, 1.79304e-01, -2.09766e-01, 1.77211e-01, -1.1887e-01, 6.32186e-02, -2.38516e-02, 5.36713e-03, -5.39737e-04),
    9: (999.995, -9.00417e-02, 3.61072e-02, 2.08446e-02, -4.65122e-02, 3.3998e-02, -1.23957e-02, 2.29634e-03, -1.8375e-04, 2.5603e-06),
    10: (-22.3047, 3.4361e-02, -8.4218e-02, 8.58658e-02, -6.17136e-02, 2.82878e-02, -8.18436e-03, 1.42807e-03, -1.35535e-04, 5.36301e-06),
    11: (1000.0, 3.82307e-02, -5.38431e-02, 4.10433e-02, -2.29199e-02, 8.43095e-03, -1.98679e-03, 2.8869e-04, -2.35904e-05, 8.30301e-07),
    12: (1.01733, -1.03384e-01, 3.20981e-02, -6.68698e-03, 2.06937e-03, -5.568e-04, 8.95575e-05, -8.13687e-06, 3.91311e-07, -7.83501e-09),
    13: (-16.368, -7.34526e-02, 2.81922e-02, -9.30067e-03, 2.33102e-03, -4.07101e-04, 4.67976e-05, -3.33704e-06, 1.32718e-07, -2.23374e-09),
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
