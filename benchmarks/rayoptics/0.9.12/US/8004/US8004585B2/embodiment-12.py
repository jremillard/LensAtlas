"""US8004585B2/embodiment-12: zoom lens, 16 elements, 12.251 to 58.5 mm, f/3.6 to 5.7. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d13, d16, d22, d29
    1: (12.251, 3.60055, 43.5988, 0.8, 11.2845, 2.0562, 6.5213, 14.233312),
    2: (26.7706, 5.1005, None, 10.1196, 4.7436, 2.3579, 2.2586, 27.638391),
    3: (58.4997, 5.70104, None, 20.3594, 1.2, 3.1478, 1.2271, 41.547939),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.77145e-05, -3.2766e-07, 4.20835e-09, -3.84294e-11, 1.53222e-13),
    16: (0.0, 3.61692e-05, -6.05514e-08, -1.68025e-09, 0.0, 0.0),
    25: (0.0, -9.27327e-05, -7.61534e-07, -1.95775e-09, 2.5842e-10, -3.50474e-12),
}  # fmt: skip


def rows(d5, d13, d16, d22, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.0, 1.2, (1.84666, 23.8)),  # 1
        (35.2394, 4.6049, (1.62299, 58.1)),
        (146.605, 0.1, None),
        (32.9943, 4.1736, (1.8042, 46.5)),
        (121.463, d5, None),  # 5
        (56.1639, 1.2, (1.85976, 40.5)),
        (8.1233, 4.3525, None),
        (-21.4565, 0.7, (1.883, 40.8)),
        (34.6483, 0.713, None),
        (22.5917, 2.5995, (1.92286, 20.9)),  # 10
        (-28.9377, 0.8386, None),
        (-13.1435, 0.8, (1.8042, 46.5)),
        (-30.7566, d13, None),
        (19.2357, 0.7, (1.81183, 28.8)),
        (10.7373, 2.4228, (1.64139, 56)),  # 15
        (-36.3936, d16, None),
        (0.0, 0.8, None),  # 17: stop
        (14.0644, 2.4307, (1.63547, 59.4)),
        (-37.4782, 0.1, None),
        (48.448, 2.0468, (1.51782, 55.4)),  # 20
        (-14.0811, 0.8, (1.80429, 46.4)),
        (13.5004, d22, None),
        (18.7784, 3.5052, (1.48749, 70.4)),
        (-15.0317, 0.0998, None),
        (-38.2271, 1.2, (1.684, 31.3)),  # 25
        (24.6473, 0.4743, None),
        (48.8799, 3.7352, (1.56071, 43.9)),
        (-10.2297, 0.7, (1.8042, 46.5)),
        (-35.259, d29, None),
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
