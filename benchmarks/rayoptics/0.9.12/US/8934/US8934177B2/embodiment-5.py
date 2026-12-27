"""US8934177B2/embodiment-5: zoom lens, 13 elements, 14.42 to 67.899 mm, f/3.6 to 5.77. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23
    1: (14.4199, 3.605, 39.8162, 1.0, 29.6722, 3.1, 6.4926, 14.94874),
    2: (31.2913, 5.15031, None, 8.8452, 14.1124, 5.2578, 12.0491, 14.948371),
    3: (67.8989, 5.7691, None, 17.2839, 2.1055, 9.0132, 11.8621, 14.94668),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 1.57162e-06, 0.0),
    16: (0.0, 1.51023e-04, 0.0),
    17: (0.0, -2.1882e-05, -9.64599e-08),
    23: (0.0, -2.16478e-05, -1.1638e-07),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.9739, 1.3, (1.84666, 23.8)),  # 1
        (22.4366, 8.3343, (1.72916, 54.7)),
        (418.6981, 0.1, (1.5134, 52.9)),
        (567.3053, d4, None),
        (249.4269, 1.15, (1.91082, 35.2)),  # 5
        (11.7997, 5.4453, None),
        (-32.3106, 0.85, (1.6968, 55.5)),
        (46.0367, 0.15, None),
        (24.3143, 2.2822, (1.94595, 18)),
        (105.2709, d10, None),  # 10
        (0.0, 1.5, None),  # 11: stop
        (10.4826, 2.3641, (1.71736, 29.5)),
        (15.5764, 0.15, None),
        (11.7408, 0.5, (1.90366, 31.3)),
        (6.8861, 4.4306, (1.5067, 70.5)),  # 15
        (106.2031, 2.2009, None),
        (33.3577, 2.9144, (1.587, 59.6)),
        (-10.9261, 0.5, (1.8061, 33.3)),
        (-18.905, d19, None),
        (889.5767, 0.6, (1.8045, 39.6)),  # 20
        (11.7812, d21, None),
        (54.3366, 4.0132, (1.5067, 70.5)),
        (-40.4859, d23, None),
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
