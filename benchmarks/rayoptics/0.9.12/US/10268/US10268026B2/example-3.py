"""US10268026B2/example-3: zoom lens, 9 elements, 1 to 1.004 mm, f/2.05 to 2.21. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d16, d18
    1: (1.0, 2.0547, 38.624, 1e10, 0.546, 0.3528, 0.5376),
    2: (0.9808, 2.0547, None, 26.958, 0.546, 0.2423, 0.6482),
    3: (1.0035, 2.215, None, 5.405, 0.4139, 0.1622, 0.8604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.683e-02, 2.6892e-02, 0.0, 0.0),
    2: (-0.3, -6.8433e-02, -3.9644e-01, 6.3204e-01, -2.2238e+00),
    16: (0.0, 4.0859e-01, 8.1892e-01, -3.512e-01, 3.6169e+00),
}  # fmt: skip


def rows(d7, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2.7161, 0.0865, (1.56907, 71.31)),  # 1
        (0.5942, 0.4838, None),
        (-1.512, 0.0703, (1.94594, 17.98)),
        (-1.6048, 0.0054, None),
        (1.9973, 0.1054, (1.83481, 42.73)),  # 5
        (6.0051, 0.2432, None),
        (0.0, d7, None),
        (0.0, 0.0054, None),  # 8: stop
        (0.9397, 0.2465, (1.49782, 82.57)),
        (-3.0467, 0.03, None),  # 10
        (1.2643, 0.1513, (1.816, 46.59)),
        (-3.2577, 0.0541, (1.62588, 35.72)),
        (0.9532, 0.2435, None),
        (-1.1296, 0.1084, (1.74077, 27.74)),
        (1.9667, 0.1393, (1.85135, 40.1)),  # 15
        (-1.8542, d16, None),
        (3.3148, 0.1307, (1.618, 63.34)),
        (-23.3972, d18, None),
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
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
