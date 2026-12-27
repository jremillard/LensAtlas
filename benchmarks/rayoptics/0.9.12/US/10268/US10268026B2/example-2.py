"""US10268026B2/example-2: zoom lens, 9 elements, 1 to 1.022 mm, f/2.05 to 0.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d7, d16, d18, d22
    1: (1.0, 2.0506, 38.6241, 0.5707, 0.2796, 0.6777, 0.037851),
    2: (0.9837, 0.0088, None, 0.5707, 0.1939, 0.7634, 0.00252),
    3: (1.0222, 0.0403, None, 0.4133, 0.1622, 0.9525, -0.146961),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.2541, -3.1095e-02, -3.1108e-01, 7.8697e-01, -2.7179e+00, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 3.8533e-01, 6.7573e-01, 1.5412e-01, 2.8386e+00, 0.0, 0.0, 2.796e-01, 6.777e-01),
}  # fmt: skip


def rows(d7, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2.1683, 0.0865, (1.6516, 58.57)),  # 1
        (0.6037, 0.4696, None),
        (-1.7338, 0.0703, (1.6516, 58.57)),
        (-2.5052, 0.0054, None),
        (2.5066, 0.1196, (1.91082, 35.25)),  # 5
        (-51.3167, 0.2432, None),
        (0.0, d7, None),  # 7: stop
        (0.0, 0.0054, None),
        (0.9353, 0.2267, (1.49782, 82.57)),
        (-2.6799, 0.03, None),  # 10
        (1.3064, 0.1581, (1.816, 46.59)),
        (-2.7803, 0.0541, (1.6398, 34.55)),
        (0.9475, 0.2049, None),
        (-1.1175, 0.1622, (1.74077, 27.74)),
        (3.0862, 0.1173, (1.85135, 40.1)),  # 15
        (-1.9644, d16, None),
        (3.4543, 0.1301, (1.618, 63.34)),
        (-8.5882, d18, None),
        (0.0, 0.0859, (1.5168, 64.2)),
        (0.0, 0.0541, None),  # 20
        (0.0, 0.0378, (1.5168, 64.2)),
        (0.0, d22, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
