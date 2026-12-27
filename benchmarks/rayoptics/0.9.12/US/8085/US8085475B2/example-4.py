"""US8085475B2/example-4: zoom lens, 15 elements, 7.2 to 13.602 mm, f/4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d9, d13, d21, d23, d26
    1: (7.2001, 4.05005, 58.9987, 17.9459, 2.1001, 1.7, 4.8308, 15.372506),
    2: (9.896, 4.05027, None, 8.0821, 1.9877, 2.0393, 8.9439, 15.845907),
    3: (13.6017, 4.05142, None, 1.5843, 1.15, 1.7, 16.5218, 15.850761),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.441439, -3.541e-05, 1.15587e-07, -3.7411e-09, 2.31717e-11, -9.50173e-14),
    12: (0.0, 4.91209e-05, -2.40723e-06, 1.65752e-07, -4.61598e-09, 0.0),
    26: (0.0, 7.10598e-05, 6.08469e-08, -1.63689e-09, 4.66337e-11, -2.92076e-13),
}  # fmt: skip


def rows(d9, d13, d21, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.73, 2.0, (1.8042, 46.5)),  # 1
        (20.5, 5.8599, None),
        (26.7738, 1.8, (1.8042, 46.5)),
        (16.1, 4.6431, None),
        (19.6, 1.55, (1.8047, 41)),  # 5
        (10.6947, 8.2691, None),
        (-298.8869, 1.2645, (1.497, 81.6)),
        (16.5741, 5.6677, (1.8061, 33.3)),
        (58.8412, d9, None),
        (19.4932, 0.7, (1.72342, 38)),  # 10
        (7.8055, 4.1682, (1.684, 31.3)),
        (65.511, 1.506, None),
        (0.0, d13, None),  # 13: stop
        (268.5429, 0.7, (1.84666, 23.8)),
        (18.6754, 2.5199, (1.51823, 59)),  # 15
        (-12.4051, 0.7879, None),
        (-9.4711, 0.8, (1.5168, 64.2)),
        (12.0042, 3.7502, (1.497, 81.6)),
        (-17.2689, 0.2, None),
        (38.7677, 2.9444, (1.497, 81.6)),  # 20
        (-18.3476, d21, None),
        (33.881, 1.0, (1.58144, 40.9)),
        (19.7967, d23, None),
        (-205.2543, 1.0, (1.80518, 25.5)),
        (58.3121, 3.355, (1.525, 70.3)),  # 25
        (-23.1748, d26, None),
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
