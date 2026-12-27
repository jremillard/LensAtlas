"""US8149297B2/embodiment-2: zoom lens, 12 elements, 4.301 to 47.415 mm, f/3.26 to 5.08. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3006, 3.26027, 42.8331, 0.305, 15.2479, 3.8073, 3.9242, 0.886644),
    2: (13.7819, 4.27212, None, 8.7502, 4.9989, 3.8429, 8.576, 0.888072),
    3: (47.4146, 5.07918, None, 18.1561, 1.24, 12.7973, 2.9364, 0.882815),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.10812, -1.77815e-03, -2.10683e-04, 6.70181e-05, -2.73725e-05, 5.38765e-06, -5.55279e-07, 2.30717e-08),
    20: (0.0, -7.73195e-04, 6.10146e-05, -8.73485e-06, 2.05233e-07, 1.29977e-08, -4.93132e-10, 4.24886e-13),
    21: (0.0, -9.05532e-04, 7.99808e-05, -1.34302e-05, 7.25546e-07, -1.80811e-08, 3.9413e-10, -6.65586e-12),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.995, 0.75, (1.84666, 23.8)),  # 1
        (19.087, 0.01, (1.56732, 42.8)),
        (19.087, 2.847, (1.497, 81.6)),
        (103.924, 0.15, None),
        (19.826, 2.179, (1.72916, 54.7)),  # 5
        (64.932, d6, None),
        (44.877, 0.4, (1.883, 40.8)),
        (5.186, 2.92, None),
        (-29.162, 0.4, (1.7859, 43.9)),
        (12.336, 0.475, None),  # 10
        (10.214, 1.341, (1.94595, 18)),
        (47.834, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.301, 1.767, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.434, 1.399, (1.80359, 40.8)),
        (47.786, 0.01, (1.56732, 42.8)),
        (47.786, 0.4, (1.84666, 23.8)),
        (5.3, d19, None),
        (11.733, 1.578, (1.51788, 70.1)),  # 20
        (-1903.051, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
