"""US8817390B2/embodiment-3: miniature camera lens, 4 elements, 2.158 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 2.158 / 2.41
HALF_FIELD = 36.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.045, None),  # 1: stop
    (1.2676, 0.587, (1.534622, 56.1603)),
    (-1.8129, 0.2324, None),
    (-0.5789, 0.27, (1.635489, 23.9114)),
    (-1.0863, 0.0814, None),  # 5
    (-2.5675, 0.4638, (1.534622, 56.1603)),
    (-0.4705, 0.02, None),
    (-100.0, 0.3, (1.534622, 56.1603)),
    (0.5424, 0.28, None),
    (0.0, 0.3, (1.514798, 54.1983)),  # 10
    (0.0, 0.4747, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.135e-01, -1.939e-01, 5.075e-01, -1.176e+01, 0.0, 0.0, 0.0),
    3: (-41.0, -1.232e+00, 3.398e-01, 1.356e+00, -5.494e+00, 3.441e+00, 0.0, 0.0),
    4: (-0.3501, 2.837e-01, -3.272e+00, 3.821e+01, -1.1e+02, 1.208e+02, 0.0, 0.0),
    5: (-2.9019, 4.75e-02, 2.188e+00, -1.284e+01, 4.564e+01, -7.967e+01, 5.049e+01, 0.0),
    6: (12.4393, 3.463e-01, 1.515e+00, -9.376e+00, 2.296e+01, -2.591e+01, 1.201e+01, -3.6e+00),
    7: (-4.4632, -4.38e-01, 2.61e+00, -7.169e+00, 1.207e+01, -8.519e+00, -2.458e-01, 1.742e+00),
    8: (0.0, -2.85e-02, -6.764e-01, 1.052e+00, -4.537e-01, 2.23e-02, 0.0, 0.0),
    9: (-7.6648, -4.506e-01, 8.781e-01, -1.748e+00, 2.258e+00, -1.741e+00, 7.191e-01, -1.215e-01),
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
