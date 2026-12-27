"""US11402615B2/table-1: miniature camera lens, 7 elements, 5.563 mm, f/1.43. RayOptics 0.9.12.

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
EPD = 5.563 / 1.43
HALF_FIELD = 39.035

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.775, None),  # 1: stop
    (2.426, 1.335, (1.5357, 74.64)),
    (7.369, 0.124, None),
    (4.265, 0.233, (1.661, 20.53)),
    (3.655, 0.611, None),  # 5
    (16.913, 0.233, (1.661, 20.53)),
    (7.004, 0.066, None),
    (11.854, 0.542, (1.5444, 55.82)),
    (69.891, 0.279, None),
    (3.288, 0.309, (1.6359, 23.82)),  # 10
    (2.704, 0.275, None),
    (2.618, 0.552, (1.5444, 55.82)),
    (-21.22, 0.61, None),
    (-4.178, 0.518, (1.5346, 55.69)),
    (4.02, 0.615, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.172, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10037, -9.9625e-04, 4.8364e-04, -8.3182e-04, 4.1476e-04, -1.6828e-04, 3.1812e-05, -3.0631e-06),
    3: (-23.815, -3.3883e-02, 1.6923e-02, -5.9006e-03, 1.4799e-03, -3.7026e-04, 7.3997e-05, -7.2038e-06),
    4: (4.3939, -7.0999e-02, 3.2191e-02, -7.7865e-03, 2.7088e-03, -1.2686e-03, 3.2113e-04, -2.2763e-05),
    5: (4.2305, -3.9817e-02, 6.1045e-03, 2.3542e-02, -2.8393e-02, 1.7236e-02, -5.5414e-03, 7.3322e-04),
    6: (99.1, -4.6678e-02, 2.6015e-02, -5.5864e-02, 5.0805e-02, -2.648e-02, 7.1741e-03, -7.7397e-04),
    7: (-62.812, -4.0936e-02, 4.6805e-02, -7.3576e-02, 5.255e-02, -2.1913e-02, 5.1501e-03, -5.0358e-04),
    8: (-32.44, -4.96e-02, 4.5322e-02, -4.3314e-02, 1.9454e-02, -4.0595e-03, 3.7966e-04, -1.0111e-05),
    9: (-43.074, -5.3869e-02, 1.7505e-02, -1.1531e-02, 3.4295e-03, 1.2683e-04, -2.8105e-04, 4.4414e-05),
    10: (-36.08, -1.8309e-02, -4.2102e-03, 1.4372e-02, -1.2165e-02, 4.0937e-03, -6.417e-04, 3.9317e-05),
    11: (-19.272, -7.7573e-02, 2.6459e-02, 5.832e-03, -9.309e-03, 3.1307e-03, -4.4314e-04, 2.3178e-05),
    12: (-8.3572, 2.2193e-03, -5.3836e-02, 3.4448e-02, -1.1807e-02, 2.133e-03, -1.9146e-04, 6.8422e-06),
    13: (39.727, 5.0543e-02, -6.3985e-02, 2.8713e-02, -7.2505e-03, 1.0303e-03, -7.54e-05, 2.2006e-06),
    14: (-0.56813, -8.6479e-02, 2.3694e-02, -1.9249e-03, -5.3747e-05, 1.8882e-05, -1.1532e-06, 2.3662e-08),
    15: (-25.325, -5.4521e-02, 1.7175e-02, -3.1502e-03, 3.3459e-04, -2.0992e-05, 7.2586e-07, -1.056e-08),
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
