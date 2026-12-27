"""US8582212B2/example-2-4: zoom lens, 8 elements, 14.28 to 41.16 mm, f/3.64 to 5.8. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (14.28, 3.64, 40.82, 26.874, 1.7, 8.587),
    2: (24.241, 4.5, None, 12.04, 4.817, 16.249),
    3: (41.16, 5.8, None, 3.1, 9.576, 28.185),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (71.0698, 2.8898e-06, -2.8831e-07, 3.5469e-09, -2.3921e-11),
    4: (1.868, -4.2096e-05, -5.0518e-07, 2.7008e-09, -2.7653e-11),
    8: (0.0, -3.241e-05, 1.8766e-08, 1.6634e-09, -1.0526e-10),
    9: (0.0, 5.4652e-05, 1.5262e-07, -3.7265e-09, -6.1662e-11),
    13: (-53.753, 2.1154e-05, -4.6684e-06, 1.5965e-07, -1.5934e-09),
    14: (-0.9154, -1.8555e-04, -2.237e-07, 9.0088e-08, -1.1775e-09),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.978, 1.8, (1.788, 47.37)),  # 1
        (12.45, 3.981, None),
        (90.0, 2.0, (1.52542, 55.78)),
        (20.18, 3.524, None),
        (22.924, 2.607, (1.84666, 23.78)),  # 5
        (49.658, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (13.846, 4.339, (1.58313, 59.46)),
        (-30.911, 3.937, None),
        (-49.029, 1.0, (1.8044, 39.59)),  # 10
        (9.821, 4.813, (1.497, 81.54)),
        (-14.605, d12, None),
        (31.473, 1.991, (1.52542, 55.78)),
        (14.165, d14, None),
        (-74.64, 2.8, (1.801, 34.97)),  # 15
        (-37.283, 12.993, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
