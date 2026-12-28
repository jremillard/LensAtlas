"""US10295796B1/embodiment-1: miniature camera lens, 7 elements, 3.878 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.878 / 2.1
HALF_FIELD = 37.415

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (15.76, 0.22, (1.6397, 23.53)),
    (9.596, 0.03, None),
    (2.213, 0.58, (1.5352, 56.09)),
    (-9.147, 0.596, None),  # 5
    (-8.688, 0.21, (1.6355, 23.97)),
    (51.301, 0.22, None),
    (-3.165, 0.256, (1.7174, 29.5)),
    (-3.81, 0.19, None),
    (-3.795, 0.765, (1.5352, 56.09)),  # 10
    (-1.015, 0.035, None),
    (-43.956, 0.617, (1.5352, 56.09)),
    (4.394, 0.045, None),
    (2.494, 0.33, (1.6562, 23.43)),
    (1.088, 0.6, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.3206e-02, 3.3563e-02, -1.6514e-02, -6.9187e-02, 6.2109e-02, 2.7439e-02, -3.4101e-02),
    3: (0.0, 7.9044e-02, -7.1075e-02, 5.6368e-02, -2.8601e-02, -6.0822e-02, 1.2232e-01, -5.8717e-02),
    4: (0.81209, 7.4443e-02, -1.2045e-01, 7.7577e-02, 3.2053e-02, -8.4225e-02, 2.9151e-02, 1.2882e-02),
    5: (0.0, -5.1212e-02, 5.9369e-02, -1.4315e-01, 1.7348e-01, 1.9471e-03, -1.6771e-01, 1.0141e-01),
    6: (0.0, -7.6382e-02, 5.2607e-02, -4.9525e-02, 2.0928e-02, 5.9437e-03, -7.8232e-03, 7.3523e-03),
    7: (0.0, -1.9947e-02, 4.7886e-02, -3.3456e-02, -3.2393e-03, 7.0258e-04, -4.8331e-04, 1.9218e-03),
    8: (5.388, -2.2011e-02, 3.1999e-02, 4.5559e-02, -9.7541e-03, -9.5648e-03, 7.1595e-04, -4.0401e-04),
    9: (2.8189, -7.1316e-02, 5.3739e-02, -9.3738e-03, 1.7838e-02, 4.2009e-03, -5.8945e-03, 2.9455e-04),
    10: (1.1113, -7.2363e-03, 2.3257e-02, 1.9806e-03, -2.2824e-03, -6.9825e-04, 2.1683e-04, 8.5134e-06),
    11: (-3.3497, -3.9999e-02, 3.5177e-02, -5.344e-03, -2.4335e-04, -2.1168e-05, 0.0, 0.0),
    12: (0.0, -3.0734e-03, 1.6703e-03, -3.2284e-04, -8.6622e-05, 2.7837e-05, -2.1954e-06, 0.0),
    13: (0.29833, -1.9379e-02, -2.3542e-04, 2.2691e-04, -1.2689e-04, 1.2916e-05, -6.5719e-08, -4.8622e-08),
    14: (-2.8859, -4.0219e-02, 4.083e-03, -1.9869e-04, 7.5139e-06, 2.4231e-06, -2.278e-07, -1.528e-08),
    15: (-5.1137, -2.5174e-02, 2.1968e-03, -5.2707e-05, 1.896e-06, 1.348e-06, -1.0073e-07, -9.8656e-09),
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
