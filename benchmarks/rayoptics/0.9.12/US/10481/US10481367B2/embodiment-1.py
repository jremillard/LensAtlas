"""US10481367B2/embodiment-1: miniature camera lens, 7 elements, 3.968 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.968 / 2.1
HALF_FIELD = 37.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (3.117, 0.18, (1.7225, 29.23)),
    (2.255, 0.102, None),
    (2.954, 0.596, (1.5445, 55.99)),
    (-11.951, 0.03, None),  # 5
    (7.641, 0.235, (1.7225, 29.23)),
    (6.539, 0.421, None),
    (12.26, 0.456, (1.6713, 19.24)),
    (4.637, 0.343, None),
    (-13.168, 1.049, (1.5352, 56.12)),  # 10
    (-1.119, 0.02, None),
    (7.552, 0.509, (1.5352, 56.12)),
    (4.682, 0.2, None),
    (6.3, 0.377, (1.5352, 56.12)),
    (1.327, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.422, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.6692, -2.4255e-02, -3.3436e-03, 6.544e-03, 4.2615e-03, -3.8966e-03, 7.2211e-04, 0.0),
    3: (-1.4268, -1.2466e-02, -3.1986e-03, 1.3555e-02, 8.624e-03, -6.071e-03, 4.6179e-03, 0.0),
    4: (-6.4467, -1.6876e-02, -2.0623e-02, -2.1594e-02, 1.8682e-03, 1.3175e-02, -1.5437e-02, 0.0),
    5: (115.5, -7.1009e-02, -1.4401e-02, -9.9262e-03, 1.0345e-03, 1.7977e-03, -3.942e-03, 6.2527e-05),
    6: (0.0, -5.085e-03, 4.5555e-03, 3.7343e-03, -5.733e-03, -9.5981e-04, -1.4477e-04, -1.2063e-04),
    7: (0.0, -2.492e-03, 9.6172e-03, 2.4028e-03, -1.737e-03, -3.5765e-03, 3.4445e-04, -6.5665e-04),
    8: (-4.188, -1.1042e-01, -1.1134e-02, -8.0625e-03, 9.5952e-03, 6.7476e-03, 4.0205e-04, -2.317e-03),
    9: (7.9219, -7.3e-02, -6.3342e-03, -6.4979e-04, -8.6329e-04, 2.8712e-04, 0.0, 0.0),
    10: (4.9695, -1.5606e-03, 1.5058e-02, -8.8227e-03, -1.2237e-04, 4.6762e-04, 0.0, 0.0),
    11: (-2.8188, -6.7175e-02, 1.8853e-02, -2.0632e-03, 6.3721e-04, 0.0, 0.0, 0.0),
    12: (8.2813, -2.1325e-02, 1.8423e-03, 6.3001e-05, -3.5086e-05, 0.0, 0.0, 0.0),
    13: (-1.1123, -1.9188e-03, -8.2591e-05, -4.847e-06, 1.1332e-06, 0.0, 0.0, 0.0),
    14: (-0.23567, 2.9636e-04, -2.0656e-04, -1.2616e-05, 3.4871e-07, 0.0, 0.0, 0.0),
    15: (-5.173, -1.0435e-02, 1.926e-03, -2.1389e-04, 7.9717e-06, 0.0, 0.0, 0.0),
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
