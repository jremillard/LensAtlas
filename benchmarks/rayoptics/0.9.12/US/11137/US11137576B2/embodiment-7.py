"""US11137576B2/embodiment-7: wide-angle lens, 8 elements, 0.95 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.95 / 1.3
HALF_FIELD = 75.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.157, 0.506, (1.639, 55.4)),  # 1
    (1.497, 1.572, None),
    (-1.79, 1.113, (1.544, 56)),
    (-1.399, 0.099, None),
    (1.77, 0.474, (1.544, 56)),  # 5
    (4.704, -0.015, None),
    (0.0, 0.393, None),  # 7: stop
    (1.582, 0.582, (1.544, 56)),
    (-1.77, 0.061, None),
    (-0.924, 0.206, (1.66, 20.4)),  # 10
    (-8.496, 0.03, None),
    (2.446, 0.264, (1.544, 56)),
    (1.731, 0.048, None),
    (193.096, 0.315, (1.544, 56)),
    (-0.834, 0.02, None),  # 15
    (0.616, 0.15, (1.534, 55.9)),
    (0.429, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.239, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.1685, -4.1865e-02, 4.7373e-02, -1.219e-02, 5.6481e-04, 0.0),
    4: (0.20949, 2.1003e-01, -3.0037e-02, 3.1169e-02, 1.3711e-02, 0.0),
    5: (1.2043, -4.7135e-02, 4.3628e-02, -6.2507e-02, 0.0, 0.0),
    6: (24.835, -4.9439e-01, 4.6321e-01, -2.7257e-01, 0.0, 0.0),
    8: (-5.8656, -1.398e-01, 2.8497e-03, -2.2811e-01, 1.659e-01, 0.0),
    9: (-1.1755, -4.1408e-01, 5.8551e-01, 4.8796e-01, -1.9397e+00, 1.1995e+00),
    10: (-5.949, -1.0896e-01, -5.4572e-01, 3.0143e+00, -4.7345e+00, 2.3636e+00),
    11: (56.151, 1.0633e+00, -3.7499e+00, 8.1599e+00, -8.3542e+00, 3.0202e+00),
    12: (-1.8967, -3.4854e-01, -4.6475e-01, 3.2032e+00, -3.5114e+00, 1.0195e+00),
    13: (-0.040305, 3.0892e-01, -4.5815e+00, 8.8148e+00, -6.5073e+00, 1.6598e+00),
    14: (90.0, 1.6401e+00, -7.8603e+00, 1.4646e+01, -1.2228e+01, 3.7538e+00),
    15: (-9.7341, -2.1087e-01, 5.8406e-01, 1.1872e-01, -4.3673e-01, 1.3435e-01),
    16: (-4.1304, -8.0464e-01, 1.0741e+00, -8.535e-01, 3.5925e-01, -5.8642e-02),
    17: (-3.6284, -5.145e-01, 6.1666e-01, -4.802e-01, 2.0717e-01, -3.9845e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
