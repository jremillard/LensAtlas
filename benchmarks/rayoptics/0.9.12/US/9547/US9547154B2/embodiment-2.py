"""US9547154B2/embodiment-2: miniature camera lens, 4 elements, 2.352 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 2.352 / 1.8
HALF_FIELD = 44.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (1.938213716, 0.671, (1.544, 56.09)),
    (-13.86250007, -0.002, None),
    (0.0, 0.238, None),
    (-10.24620787, 0.223, (1.642, 22.46)),  # 5
    (18.62755924, 0.16, None),
    (-0.850575158, 0.483, (1.544, 56.09)),
    (-0.634626709, 0.026, None),
    (1.326898506, 0.503, (1.544, 56.09)),
    (0.811386372, 0.323, None),  # 10
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-21.77737, 3.966765e-01, -1.795462e+00, 7.459632e+00, -2.276732e+01, 3.884892e+01, -2.873114e+01, 0.0, 0.0, 0.0),
    3: (-1.0231, -4.104819e-01, 3.881327e-01, -2.566679e+00, 6.682022e+00, -8.258319e+00, 3.37603e+00, 0.0, 0.0, 0.0),
    5: (-0.7599347, -9.969493e-01, 1.384998e+00, -1.688135e+01, 6.177807e+01, -8.855541e+01, 4.49446e+01, 0.0, 0.0, 0.0),
    6: (-89.04065, -2.819491e-01, 5.198925e-01, -3.27679e+00, 6.622781e+00, -5.332789e+00, 1.447432e+00, 0.0, 0.0, 0.0),
    7: (-0.3319907, 9.371477e-01, 5.954294e-01, -2.960255e+00, -3.996158e-01, 9.46709e+00, -1.050707e+01, 3.619412e+00, 0.0, 0.0),
    8: (-3.433203, -5.081457e-01, -2.855486e-01, 9.830284e+00, -4.553455e+01, 1.139317e+02, -1.697212e+02, 1.497546e+02, -7.178255e+01, 1.431978e+01),
    9: (-0.234334, -2.848821e-01, 1.084163e-03, 1.326129e-01, -1.356432e-01, -7.005224e-02, 2.29625e-01, -1.796832e-01, 6.235645e-02, -8.333592e-03),
    10: (-6.18201, -5.124499e-02, 2.352778e-02, -1.229831e-01, 2.146638e-01, -2.037958e-01, 1.14431e-01, -3.771172e-02, 6.71857e-03, -4.992218e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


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
