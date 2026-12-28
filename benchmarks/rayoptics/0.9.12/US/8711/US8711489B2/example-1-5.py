"""US8711489B2/example-1-5: zoom lens, 11 elements, 12.242 to 48.982 mm, f/3.57 to 6.43. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d9, d16, d18, d20
    1: (12.242, 3.57, 44.865, 5.4462, 30.9699, 2.0, 9.9696, 12.5),
    2: (24.478, 4.79, None, 7.265, 13.586, 5.5238, 23.3058, 11.2051),
    3: (48.982, 6.43, None, 5.6269, 1.4422, 17.4737, 25.8429, 10.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (32.2556, 4.0016e-05, -3.4885e-07, 5.8864e-10, 2.4294e-12, -8.0532e-15),
    4: (-0.7597, 3.5415e-05, -2.7107e-07, -2.8882e-09, 2.739e-11, -6.8676e-14),
    10: (-0.4685, -7.0899e-06, 7.3547e-08, 3.4418e-10, 4.2625e-12, 0.0),
    11: (-1.1167, 4.1136e-05, 3.8178e-09, -1.2688e-10, 8.8706e-12, 0.0),
    17: (553.4829, 2.1089e-04, -1.5222e-05, 8.5645e-07, -2.6209e-08, 3.0811e-10),
    18: (4.8168, 1.6472e-04, -1.6077e-05, 8.1995e-07, -2.3975e-08, 2.6635e-10),
}  # fmt: skip


def rows(d6, d9, d16, d18, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.8842, 1.5, (1.7725, 49.6)),  # 1
        (15.5188, 8.0, None),
        (100.0, 1.5, (1.58313, 59.38)),
        (14.4535, 4.34, None),
        (23.7733, 4.5, (1.84666, 23.78)),  # 5
        (188.0989, d6, None),
        (-30.9233, 0.8, (1.83481, 42.71)),
        (233.918, 1.5, (1.84666, 23.78)),
        (-310.2906, d9, None),
        (15.7662, 3.57, (1.6935, 53.21)),  # 10
        (-49.3865, 1.5, None),
        (0.0, 1.0, None),  # 12: stop
        (42.8599, 2.58, (1.48749, 70.23)),
        (424.6663, 0.8, (1.90366, 31.32)),
        (10.4753, 3.9, (1.48749, 70.23)),  # 15
        (-20.1406, d16, None),
        (-262.4056, 0.8, (1.6935, 53.21)),
        (20.4782, d18, None),
        (-125.3414, 3.0, (1.92286, 18.9)),
        (-34.444, d20, None),  # 20
        (0.0, 4.08, (1.51633, 64.14)),
        (0.0, 0.745, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
