"""US9348114B2/table-3: miniature camera lens, 6 elements, 3.979 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.979 / 1.8
HALF_FIELD = 44.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.91346, None),  # 1: stop
    (61.66409, 0.348619, (1.64, 23.3)),
    (121.93, 0.137262, None),
    (-2.8073, 0.665892, (1.565, 58)),
    (-2.28211, 0.05, None),  # 5
    (2.96014, 1.135608, (1.565, 58)),
    (-7.36673, 0.05, None),
    (32.66566, 0.3, (1.607, 26.6)),
    (2.54855, 1.052893, None),
    (-15.4403, 2.059277, (1.565, 58)),  # 10
    (-1.14098, 0.05, None),
    (2.46606, 0.453699, (1.607, 26.6)),
    (0.81173, 0.8, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.131803, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (50.0, -5.78684e-02, -1.02097e-02, -1.34149e-04, 1.45882e-03, -5.67483e-14, 4.65345e-15),
    3: (-50.0, -4.27806e-02, -6.18443e-03, 3.98794e-03, -2.46174e-04, 1.3563e-04, 1.44456e-15),
    4: (-12.365773, -4.82261e-03, 9.35531e-03, -1.39628e-03, -9.22177e-04, 3.68874e-04, 2.24355e-15),
    5: (-3.95775, -2.99783e-02, 6.89521e-03, -9.53323e-04, -3.28974e-04, -8.54905e-05, 6.31172e-05),
    6: (-8.33189, -4.23887e-03, -2.59589e-03, -4.88929e-04, 3.59506e-05, 2.37882e-05, -2.56359e-06),
    7: (4.690458, -6.99477e-03, 1.31989e-03, -9.73472e-04, 8.71043e-05, 1.33557e-05, -2.82984e-06),
    8: (50.0, 2.78708e-03, 5.99632e-04, -2.23566e-04, 8.92104e-06, 2.35223e-06, -4.01002e-07),
    9: (-3.289915, 1.06645e-02, -1.07302e-03, -7.58087e-05, 1.81116e-05, -4.69529e-07, -1.00662e-07),
    10: (6.09185, -4.07358e-03, 1.10866e-03, 4.43222e-05, -4.49377e-05, 1.6699e-05, -1.49921e-06),
    11: (-3.900773, -1.89347e-02, 2.16579e-03, -2.91208e-06, -2.01903e-05, -2.24539e-07, 4.08959e-07),
    12: (-50.0, -2.86965e-02, 2.63591e-03, 4.40978e-04, -1.92175e-04, 2.45112e-05, -1.19747e-06),
    13: (-4.723103, -2.30787e-02, 3.62195e-03, -2.29607e-04, -2.3875e-05, 3.63292e-06, -1.29702e-07),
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
