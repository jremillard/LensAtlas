"""US8817390B2/embodiment-2: miniature camera lens, 4 elements, 2.113 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 2.113 / 2.41
HALF_FIELD = 37.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.03, None),  # 1: stop
    (1.53, 0.583, (1.534622, 56.1603)),
    (-1.4053, 0.269, None),
    (-0.5542, 0.27, (1.635489, 23.9114)),
    (-1.1767, 0.0483, None),  # 5
    (-6.3097, 0.5193, (1.534622, 56.1603)),
    (-0.4766, 0.02, None),
    (-99.0084, 0.3, (1.534622, 56.1603)),
    (0.524492, 0.28, None),
    (0.0, 0.3, (1.514798, 54.1983)),  # 10
    (0.0, 0.4272, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.26e-01, -8.538e-01, 2.592e+00, -1.406e+01, 0.0, 0.0, 0.0),
    3: (-21.8, -1.305e+00, 1.51e+00, -1.029e+00, -3.746e+00, 1.447e+00, 0.0, 0.0),
    4: (-0.34, 7.278e-01, -2.477e+00, 3.497e+01, -1.082e+02, 1.227e+02, 0.0, 0.0),
    5: (-2.2, 3.08e-02, 2.405e+00, -1.258e+01, 4.436e+01, -7.945e+01, 5.302e+01, 0.0),
    6: (0.0, -1.316e-01, 2.076e+00, -1.012e+01, 2.337e+01, -2.433e+01, 7.624e+00, 0.0),
    7: (-4.58, -5.276e-01, 2.673e+00, -7.614e+00, 1.217e+01, -7.864e+00, 3.477e-01, 9.708e-01),
    8: (0.0, -9.07e-02, -6.649e-01, 1.076e+00, -6.227e-01, 1.214e-01, 0.0, 0.0),
    9: (-6.9, -4.632e-01, 9.046e-01, -1.792e+00, 2.298e+00, -1.758e+00, 7.23e-01, -1.242e-01),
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
