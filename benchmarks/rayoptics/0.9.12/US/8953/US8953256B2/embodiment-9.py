"""US8953256B2/embodiment-9: miniature camera lens, 5 elements, 3.998 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.998 / 2.25
HALF_FIELD = 35.19

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.696, 0.611, (1.5253, 55.95)),  # 1
    (-11.391, 0.146, None),  # 2: stop
    (-2.046, 0.28, (1.632, 23.4)),
    (-23.588, 0.118, None),
    (1.302, 0.28, (1.585, 29.9)),  # 5
    (1.615, 0.622, None),
    (-2.809, 0.692, (1.5253, 55.95)),
    (-0.985, 0.06, None),
    (-14.057, 0.697, (1.5253, 55.95)),
    (1.455, 0.3, None),  # 10
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.891, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.076, -5.432e-02, 2.361e-02, -1.499e-01, 1.72e-01, -1.551e-01, 4.539e-02, -6.659e-03),
    2: (0.0, 3.254e-03, -8.393e-02, 6.447e-02, -6.35e-02, 2.486e-02, 2.737e-02, -2.716e-02),
    3: (0.0, 2.967e-01, -3.488e-01, 3.102e-01, 6.903e-02, -4.549e-01, 4.807e-01, -1.824e-01),
    4: (0.0, 3.153e-02, 1.439e-02, 2.335e-02, -2.057e-02, 6.695e-02, -4.919e-02, -7.186e-03),
    5: (0.0, -3.29e-01, 1.163e-01, -3.603e-01, 4.883e-01, -2.558e-01, 3.214e-02, -1.353e-03),
    6: (0.0, -1.873e-02, -2.773e-01, 2.171e-01, 2.021e-02, -9.593e-02, 4.049e-02, -4.437e-03),
    7: (0.0, 3.347e-02, 5.347e-03, -3.285e-02, 1.371e-01, -1.816e-01, 1.076e-01, -2.592e-02),
    8: (-0.6285, 2.6e-01, -1.904e-01, 1.498e-01, -3.397e-02, 5.77e-04, -2.267e-03, 9.082e-04),
    9: (0.0, -5.737e-02, 9.633e-03, 1.925e-02, -1.11e-02, 2.512e-03, -2.316e-04, 3.474e-06),
    10: (-8.945, -8.546e-02, 4.794e-02, -2.235e-02, 7.199e-03, -1.491e-03, 1.765e-04, -8.949e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 4: 7}  # number: front surface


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
