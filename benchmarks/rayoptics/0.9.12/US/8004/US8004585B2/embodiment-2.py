"""US8004585B2/embodiment-2: zoom lens, 14 elements, 14.4 to 43.971 mm, f/3.61 to 5.49. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d25
    1: (14.4, 3.60956, 40.5373, 0.5, 2.5839, 10.3985, 15.173322),
    2: (25.1643, 4.87199, None, 2.8614, 2.3994, 4.2145, 27.318375),
    3: (43.9713, 5.49083, None, 15.6225, 3.1538, 1.6, 33.304202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0662676, 2.73404e-05, 2.59552e-08, 6.74138e-10, -1.11287e-11),
}  # fmt: skip


def rows(d4, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.8333, 1.2, (1.84666, 23.8)),  # 1
        (20.7706, 0.01, (1.56732, 42.8)),
        (20.7706, 6.2859, (1.8042, 46.5)),
        (116.3928, d4, None),
        (38.7166, 0.7, (1.883, 40.8)),  # 5
        (8.8074, 4.8072, None),
        (-44.403, 0.7, (1.8042, 46.5)),
        (23.1154, 0.15, None),
        (15.4044, 3.1537, (1.84666, 23.8)),
        (-49.2105, d10, None),  # 10
        (-18.0148, 0.8, (1.8042, 46.5)),
        (-132.8538, d12, None),
        (48.6062, 2.0321, (1.51443, 63.3)),
        (-18.578, 3.0, None),
        (0.0, 0.8, None),  # 15: stop
        (9.8131, 2.84, (1.49475, 69.6)),
        (-36.8006, 0.01, (1.56732, 42.8)),
        (-36.8006, 0.9693, (1.76995, 27.6)),
        (29.1622, 9.4676, None),
        (84.0733, 2.0838, (1.48749, 70.4)),  # 20
        (-20.12, 1.6846, None),
        (-8.4202, 0.8, (1.75221, 51.7)),
        (-15.6855, 0.15, None),
        (26.624, 2.3961, (1.54929, 46.8)),
        (6476.6787, d25, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
