"""US8537249B2/embodiment-5: zoom lens, 13 elements, 14.42 to 67.899 mm, f/3.61 to 5.77. RayOptics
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
    1: (14.4199, 3.60542, 39.8151, 1.0, 29.6858, 3.1, 6.4729, 14.948841),
    2: (31.2913, 5.15047, None, 8.8472, 14.1186, 5.2584, 12.0343, 14.948332),
    3: (67.8994, 5.76893, None, 17.2942, 2.1051, 9.0148, 11.8445, 14.947105),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 1.57114e-06, 0.0),
    16: (0.0, 1.51261e-04, 0.0),
    17: (0.0, -2.17837e-05, -9.6396e-08),
    23: (0.0, -2.17009e-05, -1.16487e-07),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.0068, 1.3, (1.84666, 23.8)),  # 1
        (22.4545, 8.3279, (1.72916, 54.7)),
        (422.6024, 0.1, (1.5134, 52.9)),
        (574.5095, d4, None),
        (251.1281, 1.15, (1.91082, 35.2)),  # 5
        (11.8057, 5.4454, None),
        (-32.2852, 0.85, (1.6968, 55.5)),
        (46.2317, 0.15, None),
        (24.3468, 2.2815, (1.94595, 18)),
        (105.6552, d10, None),  # 10
        (0.0, 1.5, None),  # 11: stop
        (10.4712, 2.3556, (1.71736, 29.5)),
        (15.585, 0.15, None),
        (11.7432, 0.5, (1.90366, 31.3)),
        (6.8802, 4.4538, (1.5067, 70.5)),  # 15
        (105.0608, 2.2021, None),
        (33.319, 2.9128, (1.587, 59.6)),
        (-10.9359, 0.5, (1.8061, 33.3)),
        (-18.9309, d19, None),
        (920.6327, 0.6, (1.8045, 39.6)),  # 20
        (11.7856, d21, None),
        (54.1873, 4.0122, (1.5067, 70.5)),
        (-40.5581, d23, None),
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
