"""US9547154B2/embodiment-3: miniature camera lens, 4 elements, 2.354 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 2.354 / 1.8
HALF_FIELD = 44.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (1.986765609, 0.68, (1.544, 56.09)),
    (-13.40015807, 0.001, None),
    (0.0, 0.241, None),
    (-13.01452693, 0.215, (1.642, 22.46)),  # 5
    (14.18207262, 0.161, None),
    (-0.8587634, 0.489, (1.544, 56.09)),
    (-0.636720641, 0.025, None),
    (1.326929379, 0.505, (1.544, 56.09)),
    (0.810330303, 0.328, None),  # 10
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-21.69835, 3.443483e-01, -1.379554e+00, 5.339244e+00, -1.6528e+01, 2.928238e+01, -2.269702e+00, 0.0, 0.0, 0.0),
    3: (-1.0231, -4.339406e-01, 7.417974e-01, -4.2634e+00, 1.105245e+01, -1.397816e+01, 6.365437e+00, 0.0, 0.0, 0.0),
    5: (-0.7599347, -1.074319e+00, 2.091521e+00, -1.998596e+01, 6.734218e+01, -9.254723e+01, 4.572555e+01, 0.0, 0.0, 0.0),
    6: (-89.04065, -3.676701e-01, 9.884165e-01, -4.427655e+00, 8.030609e+00, -6.142826e+00, 1.623563e+00, 0.0, 0.0, 0.0),
    7: (-0.3275003, 8.314431e-01, 1.11126e+00, -4.256519e+00, 1.956255e+00, 6.657354e+00, -8.68168e+00, 3.135416e+00, 0.0, 0.0),
    8: (-3.322399, -4.715007e-01, -4.325835e-01, 9.872267e+00, -4.496641e+01, 1.122459e+02, -1.664824e+02, 1.458519e+02, -6.931591e+01, 1.370263e+01),
    9: (-0.234843, -2.458901e-01, -1.216824e-01, 2.401647e-01, -3.358441e-02, -3.586247e-01, 4.858174e-01, -2.949679e-01, 8.884417e-02, -1.08012e-02),
    10: (-6.195413, -5.171263e-03, -1.343401e-01, 1.477699e-01, -6.426788e-02, -1.849741e-02, 3.434063e-02, -1.600035e-02, 3.377881e-03, -2.772887e-04),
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
