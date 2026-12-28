"""US8891180B2/example-2: zoom lens, 6 elements, 4.4 to 8.45 mm, f/2.88 to 4.24. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.4, 2.88, 37.78, 15.25, 4.4, 2.85),
    2: (12.55, 5.14, 17.16, 3.44, 14.05, 2.61),
    3: (20.9, 6.08, 10.5, 0.89, 23.7, 2.38),
    4: (16.7, 5.65, 13.06, 1.85, 18.87, 2.49),
    5: (8.45, 4.24, 24.64, 6.53, 9.23, 2.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (147.969, -1.15914e-04, 1.60396e-06, -5.35164e-09, -1.61954e-11, -1.91276e-12, 0.0),
    2: (-1.01268, 3.2268e-04, 5.11104e-06, -1.74608e-07, 1.20772e-08, -1.61077e-10, 2.49153e-13),
    6: (-0.536792, 2.39786e-04, -6.81686e-06, 1.40839e-06, 0.0, 0.0, 0.0),
    9: (-20.7615, 4.20225e-04, 6.23762e-05, -1.04938e-05, 0.0, 0.0, 0.0),
    10: (-3.05133, -7.91903e-04, 8.24169e-05, -4.83374e-06, 0.0, 0.0, 0.0),
    12: (-14.6886, -5.69748e-05, 6.29327e-06, 4.51543e-07, 0.0, 0.0, 0.0),
    13: (-231.469, -5.98676e-04, 2.77037e-05, 2.16784e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.688, 0.7, (1.85135, 40.1)),  # 1
        (4.961, 1.67, None),
        (8.301, 1.75, (1.94595, 18)),
        (15.499, d4, None),
        (0.0, -0.5, None),  # 5
        (4.557, 2.0, (1.85135, 40.1)),
        (-50.164, 0.5, (1.80518, 25.5)),
        (3.994, 0.61, None),
        (12.255, 1.3, (1.55332, 71.7)),
        (-10.916, 0.45, None),  # 10
        (-30.0, d11, None),  # 11: stop
        (24.74, 1.4, (1.58313, 59.4)),
        (-34.752, d13, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 1.0, None),  # 15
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
