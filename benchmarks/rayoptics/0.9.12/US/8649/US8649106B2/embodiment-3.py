"""US8649106B2/embodiment-3: zoom lens, 11 elements, 4.41 to 65.06 mm, f/2.42 to 5.6. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17, d19, d22
    1: (4.41, 2.42, 44.84, 0.8, 21.32, 10.06, 2.82, 2.58, 4.99),
    2: (16.02, 3.32, None, 17.58, 3.77, 4.32, 4.47, 2.66, 11.11),
    3: (32.38, 4.32, None, 25.28, 1.41, 0.6, 6.35, 4.8, 16.03),
    4: (65.06, 5.6, None, 36.17, 1.16, 0.36, 7.91, 21.97, 4.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.120708, -7.74415e-06, 0.0, 0.0, 0.0),
    12: (-0.324251, -6.10573e-05, 7.82703e-08, -1.44231e-08, 2.62605e-10),
    13: (0.590971, 1.41351e-04, -8.11089e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.923, 2.74, (1.843, 53.9)),  # 1
        (-337.606, 1.0, (1.94595, 18)),
        (272.901, d3, None),
        (154.746, 0.9, (1.85135, 40.1)),
        (7.76, 5.11, None),  # 5
        (-20.423, 0.8, (1.883, 40.8)),
        (58.169, 0.4, None),
        (26.569, 2.11, (1.92286, 18.9)),
        (-62.088, d9, None),
        (0.0, d10, None),  # 10: stop
        (0.0, 0.5, None),
        (8.524, 2.63, (1.58313, 59.4)),
        (-72.381, 1.8, None),
        (23.478, 0.7, (1.80518, 25.4)),
        (7.651, 0.33, None),  # 15
        (10.417, 2.49, (1.48749, 70.2)),
        (-16.711, d17, None),
        (54.045, 0.7, (1.48749, 70.2)),
        (9.294, d19, None),
        (12.782, 2.07, (1.497, 81.5)),  # 20
        (-161.745, 0.7, (1.72825, 28.5)),
        (178.244, d22, None),
        (0.0, 0.8, (1.49831, 65.1)),
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
