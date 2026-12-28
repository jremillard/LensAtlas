"""US9778439B2/embodiment-3: miniature camera lens, 3 elements, 2.43 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 3000.0
STOP = 1
EPD = 2.43 / 2.2
HALF_FIELD = 42.879

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.01903, None),  # 1: stop
    (1.77438, 0.78199, (1.544, 56.09)),
    (-2.11103, 0.34773, None),
    (-0.45618, 0.23565, (1.642, 22.46)),
    (-0.67549, 0.025, None),  # 5
    (1.77149, 0.99826, (1.544, 56.09)),
    (2.48171, 0.13043, None),
    (0.0, 0.22, (1.517, 64.13)),
    (0.0, 0.67996, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.9100856, -1.801374e-01, 6.376915e-01, -6.576845e+00, 2.242705e+01, -4.461228e+00, -2.285404e+02, 7.124592e+02, -8.317305e+02, 2.728246e+02),
    3: (-49.63694, -1.038543e+00, 3.667163e+00, -1.944603e+01, 7.113422e+01, -1.464612e+02, 1.538951e+02, -6.522862e+01, 2.832625e-01, -1.543681e-01),
    4: (-3.251183, -1.873186e+00, 8.095096e+00, -8.99921e+00, -1.274942e+01, 6.328323e+01, -1.229436e+02, 1.378258e+02, -7.898571e+01, 1.5468e+01),
    5: (-2.830111, -9.295677e-01, 5.651559e+00, -1.621204e+01, 4.456285e+01, -8.398777e+01, 8.961851e+01, -4.881738e+01, 1.18549e+01, -1.633535e+00),
    6: (-61.99993, -1.044794e-01, 6.230933e-01, -3.754133e+00, 1.108071e+01, -1.962419e+01, 2.121992e+01, -1.334207e+01, 4.23814e+00, -4.546224e-01),
    7: (-4.519939, -1.980745e-01, 2.466331e-01, -2.752862e-01, 1.967775e-01, -8.753474e-02, 2.241757e-02, -2.946172e-03, 1.844096e-04, -1.40748e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
