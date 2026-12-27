"""US7859765B2/example-10: zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.43 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d9, d14, d16
    1: (6.46, 3.43, 33.525, 0.4, 14.02, 5.04, 7.9),
    2: (10.9, 4.45, None, 3.35, 6.17, 7.86, 9.97),
    3: (18.61, 6.0, None, 0.5, 1.8, 15.56, 9.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.95494e-04, -2.35465e-05, -5.44605e-07, 0.0),
    6: (24.418, 4.24267e-05, -7.20819e-06, -1.31597e-06, 9.20504e-08),
    9: (0.0, -3.04196e-05, 8.34662e-06, -8.84818e-07, 3.58403e-08),
    11: (0.0, -7.59773e-05, 7.5659e-06, -1.00701e-07, 0.0),
    14: (0.0, 1.28869e-03, 3.25747e-05, 5e-06, 0.0),
    15: (0.0, -1.76067e-04, 6.45703e-05, -8.47416e-06, 4.24595e-07),
}  # fmt: skip


def rows(d6, d9, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.7, (1.883, 40.76)),  # 1
        (9.353, 1.18, None),
        (0.0, 6.5, (1.883, 40.76)),
        (0.0, 0.2, None),
        (54.585, 1.5, (1.8061, 40.92)),  # 5
        (-21.467, d6, None),
        (-15.367, 0.8, (1.883, 40.76)),
        (11.186, 1.54, (1.82114, 24.06)),
        (-108.68, d9, None),
        (0.0, -0.5, None),  # 10: stop
        (5.595, 2.3, (1.58313, 59.38)),
        (8.264, 0.6, (1.84666, 23.78)),
        (4.944, 2.5, (1.59201, 67.02)),
        (-285.753, d14, None),
        (-13.834, 1.0, (1.52542, 55.78)),  # 15
        (-18.397, d16, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.27, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.24, None),  # 20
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
