"""US10268026B2/example-4: lens with several focus positions, 9 elements, 1 to 0.984 mm, f/2.05.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, object distance, d16, d18
    1: (1.0, 2.051, 38.624, 1e10, 0.277, 0.675),
    2: (0.996, 2.051, None, 107.787, 0.254, 0.698),
    3: (0.984, 2.051, None, 27.011, 0.19, 0.762),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2534, -2.9535e-02, -3.0881e-01, 7.8703e-01, -2.6992e+00),
    16: (0.0, 4.0859e-01, 8.1892e-01, -3.512e-01, 3.6169e+00),
}  # fmt: skip


def rows(d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2.1637, 0.0865, (1.6516, 58.57)),  # 1
        (0.6042, 0.4694, None),
        (-1.7507, 0.0703, (1.67, 57.35)),
        (-2.5109, 0.0054, None),
        (2.4999, 0.1198, (1.9108, 35.25)),  # 5
        (-52.2956, 0.2432, None),
        (0.0, 0.569, None),
        (0.0, 0.0054, None),  # 8: stop
        (0.937, 0.2274, (1.4978, 82.57)),
        (-2.6585, 0.03, None),  # 10
        (1.291, 0.1576, (1.816, 46.59)),
        (-2.8071, 0.0541, (1.6398, 34.55)),
        (0.9366, 0.2032, None),
        (-1.1194, 0.1622, (1.7408, 27.74)),
        (3.0615, 0.1191, (1.8513, 40.1)),  # 15
        (-1.9609, d16, None),
        (3.3931, 0.1295, (1.618, 63.34)),
        (-9.4947, d18, None),
        (0.0, 0.0859, (1.5168, 64.2)),
        (0.0, 0.0541, None),  # 20
        (0.0, 0.0378, (1.5168, 64.2)),
        (0.0, 0.0378, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
