"""US10042142B2/embodiment-2: miniature camera lens, 3 elements, 4.464 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.464 / 1
HALF_FIELD = 42.499

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.802480611, 8.0, (1.661, 20.4)),  # 1
    (2.140162426, 6.059, None),
    (0.0, 0.0, None),  # 3: stop
    (10.28710123, 4.991, (1.565, 58)),
    (-9.906452863, 1.16, None),  # 5
    (4.168724603, 5.718, (1.565, 58)),
    (-3.28220893, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.398, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.3861468, 1.949817e-06, 2.450018e-06, -5.204611e-08, 3.916305e-10),
    2: (-2.227273, 1.832989e-02, -4.666365e-04, -2.340765e-05, 5.492639e-06),
    4: (1.304599, -1.473781e-03, -4.518104e-04, 9.780758e-05, -9.290948e-06),
    5: (4.640326, -6.661692e-03, 6.672242e-04, -4.100349e-05, 1.013915e-06),
    6: (-6.46218, 1.629476e-03, -2.311219e-04, 1.367521e-05, -5.144767e-07),
    7: (-8.013691, 1.151132e-03, -8.395231e-05, -7.723201e-07, 3.979201e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
