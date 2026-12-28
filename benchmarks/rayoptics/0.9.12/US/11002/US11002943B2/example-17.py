"""US11002943B2/example-17: miniature camera lens, 7 elements, 4.447 mm, f/2.07. RayOptics 0.9.12.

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
EPD = 4.447 / 2.07
HALF_FIELD = 37.815

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.25, None),  # 1: stop
    (1.721083, 0.634874, (1.5441, 56.1138)),
    (11.45706, 0.121172, None),
    (119.1721, 0.203286, (1.6612, 20.3532)),
    (4.475787, 0.084345, None),  # 5
    (4.525763, 0.310946, (1.5441, 56.1138)),
    (20.60825, 0.215768, None),
    (13.21519, 0.236935, (1.5441, 56.1138)),
    (16.27332, 0.210349, None),
    (-6.57315, 0.41188, (1.651, 21.4942)),  # 10
    (-10.4553, 0.371031, None),
    (3.477886, 0.631775, (1.5441, 56.1138)),
    (3.199354, 0.267164, None),
    (2.880384, 0.505977, (1.5441, 56.1138)),
    (1.71, 0.138438, None),  # 15
    (0.0, 0.21, (1.5182, 64.1973)),
    (0.0, 0.59, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.0432, -8.8e-03, 1.31e-02, -6.27e-02, 1.199e-01, -1.345e-01, 7.7e-02, -1.8e-02, -4e-04),
    3: (-26.097, -5.62e-02, 5.1e-02, -5.14e-02, 5.95e-02, -6.83e-02, 4.62e-02, -1.39e-02, -7e-05),
    4: (-99.0, -1.283e-01, 1.953e-01, -2.779e-01, 5.135e-01, -8.812e-01, 9.662e-01, -5.723e-01, 1.395e-01),
    5: (-16.567, -9.71e-02, 1.552e-01, -3.608e-01, 9.85e-01, -2.059e+00, 2.5647e+00, -1.6683e+00, 4.378e-01),
    6: (-1.6774, -3.77e-02, 6.5e-02, -4.515e-01, 1.687e+00, -3.5163e+00, 4.2391e+00, -2.6607e+00, 6.752e-01),
    7: (57.913, -5.59e-02, 5.33e-02, -3.41e-01, 1.3373e+00, -2.8539e+00, 3.4811e+00, -2.2114e+00, 5.781e-01),
    8: (-66.305, -1.749e-01, -6.35e-02, 9.63e-02, -2.061e-01, 5.819e-01, -9e-01, 6.874e-01, -1.979e-01),
    9: (19.549, -1.228e-01, -6.86e-02, 2.07e-02, 1.647e-01, -2.695e-01, 1.725e-01, -6.16e-02, 1.61e-02),
    10: (29.709, -7.09e-02, 8.26e-02, -3.062e-01, 6.009e-01, -6.459e-01, 3.344e-01, -7.61e-02, 0.0),
    11: (-31.338, -1.255e-01, 1.076e-01, -1.494e-01, 1.908e-01, -1.423e-01, 5.06e-02, -6.5e-03, 0.0),
    12: (-46.453, 3.8e-03, -1.455e-01, 1.534e-01, -1.26e-01, 7.05e-02, -2.25e-02, 2.9e-03, 0.0),
    13: (-31.504, 9.3e-03, -3.26e-02, 1.49e-02, -3.3e-03, 3e-04, -1e-05, -7e-07, 0.0),
    14: (-0.5233, -2.947e-01, 1.709e-01, -6.27e-02, 1.54e-02, -2.5e-03, 3e-04, -1e-05, 3e-07),
    15: (-0.8257, -2.584e-01, 1.353e-01, -5.65e-02, 1.66e-02, -3.2e-03, 4e-04, -3e-05, 7e-07),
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
