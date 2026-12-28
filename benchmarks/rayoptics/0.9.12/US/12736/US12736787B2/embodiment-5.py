"""US12736787B2/embodiment-5: miniature camera lens, 5 elements, 3.591 mm, f/2.2. RayOptics 0.9.12.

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
STOP = 1
EPD = 3.591 / 2.2
HALF_FIELD = 40.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.218, None),  # 1: stop
    (1.56327364, 0.62, (1.544, 55.9604)),
    (-4.22824198, 0.061, None),
    (-3.64423522, 0.214, (1.6355, 23.89)),
    (3.83608615, 0.224, None),  # 5
    (3.76334784, 0.362, (1.6355, 23.89)),
    (5.06382454, 0.28, None),
    (-3.08386542, 0.669, (1.544, 55.9604)),
    (-0.98910249, 0.649, None),
    (-0.87712484, 0.403, (1.5138, 56.78)),  # 10
    (-5.33661784, 0.1, None),
    (0.0, 0.21, (1.5168, 64.16)),
    (0.0, 0.589, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.127253, -8.976015e-02, 2.476955e-01, -2.678935e+00, 1.068596e+01, -2.334797e+01, 2.573769e+01, -1.17196e+01),
    3: (0.0, 2.440828e-01, -3.143143e-01, -7.45014e-01, 5.004874e+00, -1.292188e+01, 1.476689e+01, -6.194759e+00),
    4: (5.149044, 3.789966e-01, -5.109291e-01, -3.685933e-01, 5.050184e+00, -1.451976e+01, 1.723675e+01, -7.266677e+00),
    5: (0.0, 9.107241e-02, -4.425704e-01, 1.898373e+00, -4.040459e+00, 4.326419e+00, -2.215511e+00, 4.53243e-01),
    6: (0.0, -2.774022e-01, 4.036266e-01, -1.801455e+00, 4.494432e+00, -5.556583e+00, 3.553915e+00, -9.721683e-01),
    7: (0.0, -1.446233e-01, 3.304192e-01, -1.085692e+00, 1.862773e+00, -1.815722e+00, 1.04914e+00, -2.670243e-01),
    8: (-87.5695, -3.498948e-01, 1.09473e+00, -1.580855e+00, 1.293022e+00, -6.490782e-01, 1.903018e-01, -2.470925e-02),
    9: (-0.6120375, 1.544765e-01, -4.591261e-02, 2.987238e-01, -3.289089e-01, 1.605353e-01, -3.806476e-02, 3.77341e-03),
    10: (-2.447001, 2.664415e-01, -2.552737e-01, 1.085226e-01, -1.841012e-02, -1.466728e-03, 9.845152e-04, -1.010518e-04),
    11: (0.0, 2.028593e-01, -1.860226e-01, 9.227018e-02, -2.950861e-02, 5.886721e-03, -6.627959e-04, 3.186075e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
