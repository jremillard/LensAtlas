"""US8824059B2/table-21: zoom lens, 9 elements, 5.14 to 14.86 mm, f/2.8 to 4.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d9, d17, d21
    1: (5.14, 2.8, 46.4, 3.5, 23.405, 10.447, 0.528605),
    2: (10.0, 3.7, 25.7, 2.638, 7.791, 17.013, 0.529159),
    3: (14.86, 4.6, 17.6, 2.473, 2.533, 23.39, 0.526322),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.83e-05, -5.035e-07, -7.798e-10),
    11: (0.0, -3.384e-05, -8.764e-07, 0.0),
    12: (0.0, 1.846e-04, -2.859e-06, 7.671e-08),
    16: (0.0, 1.359e-04, -4.273e-06, 0.0),
    17: (0.0, 3.742e-04, 4.655e-06, 0.0),
}  # fmt: skip


def rows(d7, d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.331, 1.5, (1.8042, 46.5)),  # 1
        (16.659, 0.2, (1.52972, 42.7)),
        (12.789, 0.852, None),
        (17.074, 1.3, (1.83481, 42.7)),
        (8.652, 3.959, None),  # 5
        (249.303, 1.3, (1.7725, 49.6)),
        (13.217, d7, None),
        (17.004, 2.612, (1.84666, 23.8)),
        (80.028, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (8.333, 4.719, (1.4971, 81.6)),
        (-430.837, 0.262, None),
        (18.58, 3.702, (1.497, 81.6)),
        (-14.042, 2.02, (1.834, 37.3)),
        (11.437, 0.365, None),  # 15
        (11.947, 2.694, (1.59891, 65.2)),
        (-20.235, d17, None),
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
