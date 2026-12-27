"""US8339501B2/embodiment-11: zoom lens, 16 elements, 4.637 to 107.573 mm, f/2.9 to 5.41. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d14, d15, d24, d28, d30
    1: (4.6372, 2.90309, 42.2149, 0.5323, 31.053, 3.0, 8.5033, 7.5831, 0.91667),
    2: (22.1319, 3.53224, None, 24.369, 6.5733, 1.9555, 12.0958, 16.2375, 0.910481),
    3: (107.5734, 5.41392, None, 40.8201, 2.0424, 0.0, 34.1437, 7.5698, 0.470216),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    9: (0.0, 1.52329e-04, -3.63781e-06, 5.69081e-08, -5.40762e-10, 2.06397e-12, 0.0, 0.0),
    10: (-0.121767, 1.44503e-04, 5.94662e-07, -2.13992e-07, 9.91029e-09, -1.64082e-10, 0.0, 0.0),
    17: (0.0, -6.59273e-05, 3.95252e-08, -1.12415e-07, 6.62729e-09, 1.50793e-10, -1.79226e-11, 2.59787e-13),
}  # fmt: skip


def rows(d8, d14, d15, d24, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (109.64, 1.25, (1.90366, 31.3)),  # 1
        (46.695, 0.01, (1.56732, 42.8)),
        (46.695, 3.901, (1.48749, 70.4)),
        (304.541, 0.15, None),
        (53.097, 3.651, (1.497, 81.6)),  # 5
        (0.0, 0.15, None),
        (39.66, 3.019, (1.618, 63.4)),
        (101.975, d8, None),
        (5000.0, 1.2, (1.8047, 41)),
        (7.128, 4.637, None),  # 10
        (-23.779, 0.7, (1.7725, 49.6)),
        (24.252, 0.085, None),
        (16.496, 2.09, (1.92286, 20.9)),
        (-244.766, d14, None),
        (0.0, d15, None),  # 15: stop
        (0.0, 1.2, None),
        (14.165, 1.772, (1.58332, 59.1)),
        (-64.376, 4.254, None),
        (21.592, 1.536, (1.60311, 60.7)),
        (-29.17, 0.01, (1.56732, 42.8)),  # 20
        (-29.17, 0.7, (1.8061, 33.3)),
        (14.091, 0.552, None),
        (94.8, 1.375, (1.497, 81.6)),
        (-16.813, d24, None),
        (20.202, 2.163, (1.60311, 60.7)),  # 25
        (-24.284, 0.01, (1.56732, 42.8)),
        (-24.284, 0.6, (1.71736, 29.5)),
        (-131.651, d28, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d30, None),  # 30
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
