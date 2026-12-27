"""US11150445B2/example-4: miniature camera lens, 7 elements, 4.81 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 4.81 / 1.7
HALF_FIELD = 39.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.355, None),  # 1: stop
    (2.4118, 0.6486, (1.5445, 55.98)),
    (6.165, 0.2042, None),
    (3.3506, 0.25, (1.6612, 20.37)),
    (2.6345, 0.3751, None),  # 5
    (6.1259, 0.6772, (1.5445, 55.98)),
    (-10.2539, 0.4003, None),
    (-1.4727, 0.3893, (1.6709, 19.48)),
    (-2.1604, 0.055, None),
    (1.9259, 0.4509, (1.5445, 55.98)),  # 10
    (2.5681, 0.4945, None),
    (5.9513, 0.45, (1.5348, 55.66)),
    (-17.0389, 0.213, None),
    (4.22, 0.449, (1.5348, 55.66)),
    (1.5606, 0.2262, None),  # 15
    (0.0, 0.21, (1.563, 51.3)),
    (0.0, 0.7791, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -5.12156e-03, 8.14997e-03, -1.3564e-02, 8.2311e-03, -2.61986e-03, 9.6806e-05, 0.0, 0.0, 0.0),
    3: (0.0, -3.91895e-02, 1.78414e-03, 1.198e-02, -1.50224e-02, 6.26251e-03, -1.02142e-03, 0.0, 0.0, 0.0),
    4: (0.0, -1.17539e-01, 1.09658e-02, 4.78132e-02, -4.60228e-02, 2.02984e-02, -3.33101e-03, 0.0, 0.0, 0.0),
    5: (0.0, -1.06661e-01, 1.01744e-02, 3.53407e-02, -3.20716e-02, 1.32382e-02, -1.71338e-03, 0.0, 0.0, 0.0),
    6: (0.0, -2.41304e-02, -1.92635e-02, 4.67371e-03, -4.74448e-03, -6.87516e-04, 1.20427e-03, 0.0, 0.0, 0.0),
    7: (0.0, -1.92927e-02, -1.56585e-02, -3.50175e-03, 2.75016e-03, -4.53028e-04, 9.90835e-05, 0.0, 0.0, 0.0),
    8: (-1.00617, 8.95765e-02, -9.74797e-02, 4.3801e-02, 2.10198e-02, -2.62247e-02, 8.95638e-03, -1.05039e-03, 0.0, 0.0),
    9: (0.0, 6.81643e-03, 1.12799e-03, -1.05741e-02, 2.31412e-02, -1.27788e-02, 2.8224e-03, -2.02537e-04, 0.0, 0.0),
    10: (-2.92961, -7.29819e-02, 6.12415e-02, -7.32214e-02, 6.44717e-02, -3.70182e-02, 1.33201e-02, -2.91132e-03, 3.5051e-04, -1.76301e-05),
    11: (0.0, -2.37989e-02, -3.92616e-02, 2.82706e-02, -1.07254e-02, 2.34535e-03, -3.2809e-04, 3.4576e-05, -2.89978e-06, 1.278e-07),
    12: (0.0, 6.949e-02, -7.85992e-02, 2.59756e-02, -5.54638e-03, 9.15024e-04, -9.54053e-05, 2.51485e-06, 4.6049e-07, -3.16068e-08),
    13: (0.0, 1.73757e-01, -1.36764e-01, 5.29535e-02, -1.23795e-02, 1.86262e-03, -1.91332e-04, 1.38935e-05, -6.67046e-07, 1.56197e-08),
    14: (0.0, -1.02228e-01, 1.87516e-02, 1.25493e-03, 1.08148e-04, -5.40722e-04, 1.63223e-04, -2.13107e-05, 1.33221e-06, -3.26525e-08),
    15: (-5.76454, -8.22692e-02, 3.13008e-02, -9.31168e-03, 2.28338e-03, -4.44826e-04, 6.01902e-05, -5.00878e-06, 2.2618e-07, -4.21474e-09),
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
