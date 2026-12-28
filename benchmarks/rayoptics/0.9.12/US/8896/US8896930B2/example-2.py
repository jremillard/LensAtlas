"""US8896930B2/example-2: zoom lens, 12 elements, 3.99 to 55.68 mm, f/1.85 to 3.3. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d17
    1: (3.99, 1.85, 29.42, 0.7, 24.34, 4.86, 1.48),
    2: (33.8, 2.9, 3.81, 20.8, 4.24, 2.5, 3.84),
    3: (55.68, 3.3, 2.31, 23.54, 1.5, 4.73, 1.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.84777, -3.23296e-05, 1.50941e-06, -6.12486e-08, 1.44897e-09),
    14: (0.0, 6.55147e-05, 5.16504e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d14, d17):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.566, 1.0, (1.84666, 23.9)),  # 1
        (24.189, 4.73, (1.60311, 60.6)),
        (523.227, 0.18, None),
        (23.631, 3.22, (1.6968, 55.5)),
        (63.993, d5, None),  # 5
        (47.618, 0.65, (1.883, 40.8)),
        (5.763, 2.78, None),
        (-21.692, 0.6, (1.804, 46.6)),
        (17.32, 0.56, None),
        (12.571, 1.6, (1.92286, 18.9)),  # 10
        (89.965, d11, None),
        (0.0, 1.3, None),  # 12: stop
        (15.147, 1.98, (1.58313, 59.4)),
        (-29.825, d14, None),
        (12.201, 0.6, (1.80518, 25.4)),  # 15
        (5.62, 2.91, (1.60311, 60.6)),
        (-19.65, d17, None),
        (-61.55, 1.2, (1.76182, 26.5)),
        (-9.573, 0.7, (1.60342, 38)),
        (6.103, 1.78, None),  # 20
        (8.206, 1.59, (1.48749, 70.2)),
        (-33.399, 3.38, None),
        (0.0, 2.4, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
