"""US8970966B2/example-2: camera lens, 6 elements, 39 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 39 / 2.8
HALF_FIELD = 29.02

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    10: (0.0, -3.4255e-05, 4.6012e-08, -2.0635e-09, 1.3485e-11),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.185, 3.07, (1.83481, 42.7)),  # 1
    (-93.918, 1.2, (1.53172, 48.8)),
    (13.191, 2.2, None),
    (15.211, 2.01, (1.6968, 55.5)),
    (28.38, 2.33, None),  # 5
    (0.0, 5.12, None),  # 6: stop
    (-11.637, 1.0, (1.69895, 30.1)),
    (132.356, 3.35, (1.83481, 42.7)),
    (-18.087, 0.15, None),
    (-39.511, 3.08, (1.58313, 59.4)),  # 10
    (-15.371, 39.0, None),
]


def build(angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = build(HALF_FIELD)
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
