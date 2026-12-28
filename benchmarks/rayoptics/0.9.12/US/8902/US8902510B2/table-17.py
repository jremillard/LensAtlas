"""US8902510B2/table-17: zoom lens, 9 elements, 5.14 to 14.86 mm, f/2.8 to 4.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d17, d21
    1: (5.14, 2.8, 46.2, 21.728, 9.687, 0.528362),
    2: (10.0, 3.7, 25.5, 7.057, 15.505, 0.528259),
    3: (14.86, 4.6, 17.5, 1.988, 21.317, 0.529165),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.621e-05, -1.494e-07, -4.856e-09),
    11: (0.0, -6.786e-05, -9.051e-07, 0.0),
    12: (0.0, 3.234e-04, -5.863e-06, 1.604e-07),
    16: (0.0, 4.793e-04, -1.44e-05, 0.0),
    17: (0.0, 5.626e-04, 2.871e-06, 0.0),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.339, 1.64, (1.7725, 49.6)),  # 1
        (14.42, 0.2, (1.52972, 42.7)),
        (11.978, 1.44, None),
        (17.55, 1.2, (1.8042, 46.5)),
        (8.6, 3.86, None),  # 5
        (-447.347, 1.2, (1.7725, 49.6)),
        (12.8, 2.763, None),
        (16.9, 2.529, (1.84666, 23.8)),
        (68.597, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (7.991, 5.22, (1.497, 81.6)),
        (-33.33, 0.28, None),
        (14.372, 2.42, (1.497, 81.6)),
        (-16.821, 2.02, (1.834, 37.3)),
        (9.93, 0.39, None),  # 15
        (15.811, 2.29, (1.55332, 71.7)),
        (-20.704, d17, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.62, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 20
        (0.0, d21, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
