"""US8817390B2/embodiment-1: miniature camera lens, 4 elements, 2.143 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 2.143 / 2.41
HALF_FIELD = 36.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.034, None),  # 1: stop
    (1.4685, 0.586, (1.534622, 56.1603)),
    (-1.4872, 0.268, None),
    (-0.5655, 0.27, (1.635489, 23.9114)),
    (-1.2411, 0.054, None),  # 5
    (-8.7135, 0.4988, (1.534622, 56.1603)),
    (-0.5154, 0.0381, None),
    (-106.5454, 0.3, (1.534622, 56.1603)),
    (0.5687, 0.28, None),
    (0.0, 0.3, (1.514798, 54.1983)),  # 10
    (0.0, 0.4244, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.179e-01, -7.746e-01, 2.453e+00, -1.367e+01, 0.0, 0.0, 0.0),
    3: (-26.3, -1.304e+00, 1.496e+00, -1.059e+00, -3.647e+00, 1.447e+00, 0.0, 0.0),
    4: (-0.311, 6.668e-01, -2.5e+00, 3.525e+01, -1.084e+02, 1.227e+02, 0.0, 0.0),
    5: (-1.63, 8.918e-03, 2.435e+00, -1.255e+01, 4.448e+01, -7.945e+01, 5.302e+01, 0.0),
    6: (0.0, -1.262e-01, 2.018e+00, -1.029e+01, 2.359e+01, -2.444e+01, 7.624e+00, 0.0),
    7: (-4.8, -4.535e-01, 2.619e+00, -7.665e+00, 1.211e+01, -7.822e+00, 3.97e-01, 9.976e-01),
    8: (0.0, -1.093e-01, -6.658e-01, 1.092e+00, -5.954e-01, 1.011e-01, 0.0, 0.0),
    9: (-6.7, -4.872e-01, 9.329e-01, -1.806e+00, 2.293e+00, -1.749e+00, 7.21e-01, -1.244e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
