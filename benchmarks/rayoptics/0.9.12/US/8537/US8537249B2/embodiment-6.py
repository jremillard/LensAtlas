"""US8537249B2/embodiment-6: zoom lens, 13 elements, 15.45 to 72.749 mm, f/3.61 to 5.77. RayOptics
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
    1: (15.4499, 3.60501, 38.0736, 1.0, 29.2037, 3.1, 8.0163, 14.94876),
    2: (33.526, 5.15015, None, 8.8945, 13.8181, 5.2151, 13.3922, 14.948074),
    3: (72.7493, 5.76899, None, 17.7046, 2.0865, 8.2694, 13.2594, 14.947295),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 1.70243e-06, 0.0),
    16: (0.0, 1.42185e-04, 0.0),
    17: (0.0, -1.9798e-05, -1.62905e-07),
    23: (0.0, -1.96388e-05, -9.98887e-08),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.071, 1.3, (1.84666, 23.8)),  # 1
        (21.6931, 7.4515, (1.72916, 54.7)),
        (545.3504, 0.1, (1.5134, 52.9)),
        (793.0188, d4, None),
        (385.581, 1.15, (1.91082, 35.2)),  # 5
        (11.9935, 5.0958, None),
        (-31.5926, 0.85, (1.6968, 55.5)),
        (47.7456, 0.15, None),
        (24.8399, 2.2628, (1.94595, 18)),
        (127.0774, d10, None),  # 10
        (0.0, 1.5, None),  # 11: stop
        (10.7886, 2.3134, (1.71736, 29.5)),
        (16.0246, 0.15, None),
        (12.2022, 0.5, (1.90366, 31.3)),
        (7.1808, 4.6154, (1.5067, 70.5)),  # 15
        (161.5343, 2.1853, None),
        (33.9667, 3.053, (1.587, 59.6)),
        (-11.4187, 0.5, (1.8061, 33.3)),
        (-19.5153, d19, None),
        (443.4521, 0.6, (1.8045, 39.6)),  # 20
        (11.8451, d21, None),
        (57.3372, 3.9527, (1.5067, 70.5)),
        (-43.3036, d23, None),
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
