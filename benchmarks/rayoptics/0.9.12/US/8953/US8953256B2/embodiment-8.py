"""US8953256B2/embodiment-8: miniature camera lens, 5 elements, 3.973 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 3.973 / 2.25
HALF_FIELD = 35.36

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.798, 0.658, (1.497, 81.61)),  # 1
    (-4.847, 0.128, None),  # 2: stop
    (-2.136, 0.28, (1.5837, 30.13)),
    (-33.794, 0.099, None),
    (1.417, 0.28, (1.6142, 25.58)),  # 5
    (1.66, 0.635, None),
    (-3.018, 0.746, (1.5346, 56.16)),
    (-0.988, 0.05, None),
    (-5.267, 0.767, (1.5094, 55.87)),
    (1.399, 0.3, None),  # 10
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.675, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.9857, -5.883e-02, 1.993e-02, -1.502e-01, 1.74e-01, -1.545e-01, 4.972e-02, -1.251e-04),
    2: (0.0, 1.656e-02, -7.838e-02, 6.235e-02, -6.231e-02, 2.767e-02, 3.235e-02, -3.164e-02),
    3: (0.0, 2.983e-01, -3.529e-01, 3.171e-01, 7.763e-02, -4.565e-01, 4.687e-01, -1.822e-01),
    4: (0.0, -1.421e-02, 7.156e-03, 2.153e-02, -1.701e-02, 6.676e-02, -5.767e-02, -7.793e-03),
    5: (0.0, -3.046e-01, 1.167e-01, -3.441e-01, 4.981e-01, -2.527e-01, 2.941e-02, -1.389e-02),
    6: (0.0, -1.023e-02, -2.648e-01, 2.24e-01, 2.438e-02, -9.649e-02, 3.818e-02, -5.407e-03),
    7: (0.0, 2.546e-02, -6.695e-03, -3.315e-02, 1.393e-01, -1.815e-01, 1.067e-01, -2.663e-02),
    8: (-0.6215, 2.66e-01, -1.911e-01, 1.49e-01, -3.423e-02, 5.954e-04, -2.257e-03, 9.1e-04),
    9: (0.0, -5.1e-02, 1.173e-02, 1.946e-02, -1.116e-02, 2.483e-03, -2.395e-04, 1.364e-06),
    10: (-8.866, -8.188e-02, 4.682e-02, -2.244e-02, 7.206e-03, -1.49e-03, 1.764e-04, -8.989e-06),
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
