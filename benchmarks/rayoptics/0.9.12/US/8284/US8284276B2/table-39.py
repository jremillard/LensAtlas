"""US8284276B2/table-39: zoom lens, 12 elements, 4.3 to 47.458 mm, f/3.26 to 5.06. RayOptics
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
    1: (4.2998, 3.26307, 42.8635, 0.305, 15.2547, 3.9267, 3.8829, 0.873642),
    2: (13.8577, 4.22605, None, 9.0407, 5.0015, 3.703, 8.5661, 0.868065),
    3: (47.4583, 5.06442, None, 18.2431, 1.24, 12.8393, 2.8474, 0.866849),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    14: (0.0, -4.87214e-04, -3.67232e-05, 1.22587e-05, -2.94245e-06, 3.29255e-07, -9.71641e-09, -7.68082e-10),
    18: (0.0, -1.16235e-03, -7.02341e-05, 8.26548e-07, -1.03094e-06, 2.73287e-07, -5.65024e-08, 5.26646e-09),
    20: (0.0, -5.35774e-04, 3.02823e-05, -9.38385e-06, 5.44017e-07, 4.39358e-09, -1.4136e-09, 2.98041e-11),
    21: (0.0, -6.64748e-04, 3.66417e-05, -1.31889e-05, 1.02733e-06, -2.21503e-08, -8.57851e-10, 3.13948e-11),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.296, 0.75, (1.84666, 23.8)),  # 1
        (19.189, 0.01, (1.56732, 42.8)),
        (19.189, 2.857, (1.497, 81.6)),
        (108.033, 0.15, None),
        (20.453, 2.176, (1.72916, 54.7)),  # 5
        (72.919, d6, None),
        (51.45, 0.4, (1.883, 40.8)),
        (5.225, 2.88, None),
        (-33.139, 0.4, (1.7859, 43.9)),
        (11.811, 0.467, None),  # 10
        (9.759, 1.389, (1.94595, 18)),
        (40.8, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.917, 1.834, (1.60602, 57.4)),
        (-12.3, 0.01, (1.56732, 42.8)),  # 15
        (-12.3, 0.744, (1.84666, 23.8)),
        (-20.458, 1.34, None),
        (10.299, 0.803, (1.9954, 20.7)),
        (5.316, d19, None),
        (11.888, 1.577, (1.51835, 70.3)),  # 20
        (-586.414, d21, None),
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
