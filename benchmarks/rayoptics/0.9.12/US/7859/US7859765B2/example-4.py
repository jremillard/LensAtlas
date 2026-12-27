"""US7859765B2/example-4: zoom lens, 9 elements, 6.46 to 18.61 mm, f/3.24 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d7, d12, d16
    1: (6.46, 3.24, 33.415, 0.6, 12.51, 6.18, 2.9),
    2: (10.9, 4.32, None, 3.43, 5.51, 4.92, 8.33),
    3: (18.61, 6.0, None, 0.6, 1.5, 4.41, 15.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.463, 1.14372e-04, 1.27139e-06, 7.72338e-09, -5.79803e-10),
    3: (0.0, -1.56736e-03, -3.43864e-05, -1.1628e-06, 0.0),
    4: (0.0, -1.05374e-03, -3.06515e-05, -2.23376e-07, 3.46638e-09),
    7: (0.0, -5.65781e-05, 5.12392e-07, -1.28807e-07, 9.30988e-09),
    9: (0.0, -1.19217e-04, 9.45301e-07, 3.71159e-07, 0.0),
    12: (0.0, 1.46563e-03, 2.40652e-05, 5.48591e-06, 0.0),
    15: (-7.143, -2.70642e-03, 1.40791e-04, -7.41075e-06, 1.86143e-07),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-11.115, 7.4, (1.90366, 31.32)),  # 1
        (0.0, 0.4, None),
        (128.034, 1.5, (1.7552, 27.51)),
        (-17.211, d4, None),
        (-10.244, 0.8, (1.883, 40.76)),  # 5
        (18.146, 1.54, (1.82114, 24.06)),
        (-26.128, d7, None),
        (0.0, -0.5, None),  # 8: stop
        (5.441, 2.3, (1.58313, 59.38)),
        (35.722, 0.58, (1.84666, 23.78)),  # 10
        (8.821, 2.5, (1.59201, 67.02)),
        (-84.061, d12, None),
        (74.33, 1.6, (1.497, 81.54)),
        (-9.8, 0.7, None),
        (-6.8, 0.6, (1.53996, 59.46)),  # 15
        (1315.793, d16, None),
        (0.0, 0.86, (1.53996, 59.45)),
        (0.0, 0.27, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.36, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
