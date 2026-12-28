"""US8941925B2/table-5: zoom lens, 13 elements, 4.6 to 118.21 mm, f/3.4 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d25, d27
    1: (4.6, 3.4, 40.1, 0.5, 21.477, 3.652, 2.971, 2.5, 1.129119),
    2: (23.32, 5.1, 9.6, 20.183, 6.898, 5.707, 4.318, 8.142, 1.129932),
    3: (118.21, 6.2, 2.0, 34.769, 0.55, 3.38, 16.324, 5.767, 1.131633),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.964e-04, -8.192e-07, -7.889e-09, 0.0),
    7: (0.0, 9.621e-05, 4.721e-06, 1.088e-07, 5.578e-09),
    15: (-1.0, -6.951e-05, -9.894e-06, -2.533e-07, -7.626e-08),
    16: (0.0, -6.76e-05, -1.161e-05, -1.752e-06, 0.0),
    22: (0.0, 3.497e-04, 1.071e-04, -8.486e-06, 1.665e-07),
    23: (0.0, 3.25e-04, 8.845e-05, -5.074e-06, 0.0),
    24: (0.0, -5.012e-04, -2.57e-06, -3.98e-07, -7.153e-09),
    25: (0.0, -5.89e-04, -9.475e-06, -3.322e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.022, 1.2, (1.834, 37.3)),  # 1
        (26.69, 3.87, (1.437, 95.1)),
        (-815.0, 0.1, None),
        (26.245, 2.87, (1.59282, 68.6)),
        (141.051, d5, None),  # 5
        (277.755, 0.7, (1.76802, 49.2)),
        (6.109, 2.29, None),
        (23.476, 1.11, (1.834, 37.3)),
        (77.531, 1.28, None),
        (-11.291, 0.6, (1.72916, 54.7)),  # 10
        (18.397, 0.1, None),
        (14.18, 1.6, (1.92286, 20.9)),
        (214.655, d13, None),
        (0.0, 0.0, None),  # 14: stop
        (6.882, 3.0, (1.58913, 61.2)),  # 15
        (-16.69, 0.1, None),
        (18.144, 1.77, (1.618, 63.4)),
        (-7.56, 0.5, (1.883, 40.8)),
        (5.941, 0.54, None),
        (8.192, 2.0, (1.48749, 70.4)),  # 20
        (-8.192, d21, None),
        (-16.371, 0.75, (1.4971, 81.6)),
        (20.81, d23, None),
        (11.5, 1.9, (1.54358, 55.7)),
        (38.151, d25, None),  # 25
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, d27, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
