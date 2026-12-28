"""US11137576B2/embodiment-8: wide-angle lens, 8 elements, 0.95 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 0.95 / 1.45
HALF_FIELD = 70.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.13, 0.729, (1.639, 55.4)),  # 1
    (1.425, 1.485, None),
    (-1.628, 1.083, (1.544, 56)),
    (-1.377, 0.03, None),
    (1.633, 0.489, (1.534, 55.9)),  # 5
    (4.683, 0.111, None),
    (0.0, 0.367, None),  # 7: stop
    (1.519, 0.595, (1.544, 56)),
    (-1.996, 0.072, None),
    (-0.81, 0.18, (1.68, 18.4)),  # 10
    (-3.727, 0.03, None),
    (1.449, 0.231, (1.534, 55.9)),
    (1.598, 0.076, None),
    (-5.535, 0.181, (1.56, 45)),
    (-0.875, 0.02, None),  # 15
    (0.732, 0.15, (1.544, 56)),
    (0.494, 0.25, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.1925, -2.1782e-02, 5.1222e-02, -1.5761e-02, 6.8973e-04, 0.0),
    4: (0.21273, 2.4026e-01, -6.5372e-02, 9.5928e-02, -1.7566e-02, 0.0),
    5: (0.82005, -5.3729e-02, -1.2997e-02, 2.7813e-03, 0.0, 0.0),
    6: (24.097, -4.7721e-01, 4.183e-01, -2.1668e-01, 0.0, 0.0),
    8: (-3.3967, -1.1363e-01, 1.1522e-01, -4.0646e-01, 2.5485e-01, 0.0),
    9: (-0.35016, -4.2213e-01, 2.6418e-01, 1.8494e+00, -4.3996e+00, 2.7247e+00),
    10: (-5.8011, 4.5642e-02, -1.42e+00, 6.0423e+00, -9.6939e+00, 5.2261e+00),
    11: (0.91403, 1.1097e+00, -4.0686e+00, 9.2467e+00, -9.5919e+00, 3.4515e+00),
    12: (-9.0586, -2.9029e-01, -1.5437e+00, 5.4341e+00, -4.897e+00, 1.067e+00),
    13: (-0.5793, 4.6702e-01, -5.4565e+00, 1.0418e+01, -7.5673e+00, 1.8108e+00),
    14: (-90.0, 2.2348e+00, -9.7452e+00, 1.7219e+01, -1.3982e+01, 4.2711e+00),
    15: (-13.152, 3.3419e-01, -1.8578e+00, 4.9088e+00, -4.7815e+00, 1.6137e+00),
    16: (-2.993, -1.6458e+00, 2.8189e+00, -2.282e+00, 8.9995e-01, -1.3697e-01),
    17: (-4.7993, -7.0924e-01, 9.3338e-01, -6.1893e-01, 1.9918e-01, -2.8156e-02),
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
