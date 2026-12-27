"""US8000025B2/table-39: zoom lens, 12 elements, 4.305 to 47.525 mm, f/3.28 to 5.09. RayOptics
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
    1: (4.3048, 3.27976, 42.1035, 0.3128, 15.4915, 3.6609, 4.0031, 0.888379),
    2: (13.8679, 4.31031, None, 8.5714, 4.8361, 3.3086, 8.9256, 0.885254),
    3: (47.5254, 5.08742, None, 18.1764, 1.1, 12.5531, 3.0725, 0.887974),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (0.04934, -1.8053e-03, -2.1596e-04, 7.2618e-05, -2.85091e-05, 5.36254e-06, -5.29374e-07, 2.12136e-08),
    20: (0.0, -6.76168e-04, 6.14842e-05, -8.88672e-06, 2.02317e-07, 1.30872e-08, -4.92808e-10, 0.0),
    21: (0.0, -7.33588e-04, 7.8855e-05, -1.40407e-05, 7.58234e-07, -1.68517e-08, 1.72428e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.953, 0.75, (1.84666, 23.8)),  # 1
        (19.074, 0.01, (1.56732, 42.8)),
        (19.074, 2.847, (1.497, 81.6)),
        (102.599, 0.15, None),
        (19.755, 2.179, (1.72916, 54.7)),  # 5
        (63.585, d6, None),
        (41.656, 0.4, (1.883, 40.8)),
        (5.199, 2.92, None),
        (-29.778, 0.4, (1.7859, 43.9)),
        (12.492, 0.475, None),  # 10
        (10.24, 1.331, (1.94595, 18)),
        (46.298, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.304, 1.767, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.567, 1.399, (1.80359, 40.8)),
        (48.96, 0.01, (1.56732, 42.8)),
        (48.96, 0.4, (1.84666, 23.8)),
        (5.342, d19, None),
        (11.726, 1.578, (1.51788, 70.1)),  # 20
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
