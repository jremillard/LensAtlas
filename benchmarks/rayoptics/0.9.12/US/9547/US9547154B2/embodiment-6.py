"""US9547154B2/embodiment-6: miniature camera lens, 4 elements, 3.432 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 2
EPD = 3.432 / 2.28
HALF_FIELD = 39.5498

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (1.509818182, 0.618, (1.535, 56.07)),  # 2: stop
    (8.53969299, 0.329, None),
    (-6.014903199, 0.354, (1.535, 56.07)),
    (-1.984502862, 0.116, None),  # 5
    (-1.059010347, 0.4, (1.642, 22.46)),
    (-4.151190913, 0.209, None),
    (1.152314669, 0.971, (1.535, 56.07)),
    (1.5669645, 0.174, None),
    (0.0, 0.61, (1.517, 64.13)),  # 10
    (0.0, 0.67, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.91608, -1.049827e-01, 5.814123e-01, -6.718107e+00, 3.531928e+01, -1.101217e+02, 2.064916e+02, -2.297285e+02, 1.385918e+02, -3.506966e+01),
    3: (-99.0, -7.009159e-02, 1.328381e-01, -9.116008e-01, 7.640451e-01, 3.05178e+00, -9.347255e+00, 8.045808e+00, -1.221506e+00, 1.406385e-01),
    4: (31.26612, -1.451689e-01, 6.303788e-01, -1.132911e+01, 6.805609e+01, -2.379915e+02, 4.983122e+02, -6.30979e+02, 4.48459e+02, -1.380228e+02),
    5: (-7.965379, -4.538029e-01, 1.530283e+00, -1.236917e+01, 4.610285e+01, -9.647195e+01, 1.170989e+02, -7.956394e+01, 2.631311e+01, -3.193777e+00),
    6: (-0.8303619, -5.412535e-01, 2.791713e+00, -1.513262e+01, 5.138291e+01, -9.520918e+01, 9.234444e+01, -3.388934e+01, -1.040105e+01, 8.371347e+00),
    7: (-6.965851, -1.203501e+00, 3.66683e+00, -8.896333e+00, 1.655336e+01, -2.064112e+01, 1.655931e+01, -8.186992e+00, 2.273253e+00, -2.718499e-01),
    8: (-11.87975, -4.135674e-01, 2.543691e-01, -2.660257e-03, -1.503202e-01, 1.195738e-01, -4.203653e-02, 7.846661e-03, -7.498286e-04, 2.899932e-05),
    9: (-0.7017602, -2.64281e-01, 1.378942e-01, -6.371856e-02, 2.2458e-02, -6.023087e-03, 1.127358e-03, -1.323108e-04, 8.321783e-06, -2.161104e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
