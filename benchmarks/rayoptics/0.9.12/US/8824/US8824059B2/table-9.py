"""US8824059B2/table-9: zoom lens, 9 elements, 5.14 to 14.79 mm, f/2.8 to 4.6. RayOptics 0.9.12.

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
    1: (5.14, 2.8, 46.1, 4.828, 20.076, 9.198, 0.528068),
    2: (10.01, 3.7, 25.5, 3.577, 6.12, 15.067, 0.527196),
    3: (14.79, 4.6, 17.6, 3.373, 1.343, 20.615, 0.527147),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.135e-05, -2.976e-07, 4.932e-10),
    11: (0.0, -7.119e-05, -2.973e-06, 0.0),
    12: (0.0, 4.369e-04, -1.219e-05, 2.646e-07),
    16: (0.0, 6.438e-04, -1.986e-05, 0.0),
    17: (0.0, 7.189e-04, 3.582e-06, 0.0),
}  # fmt: skip


def rows(d7, d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.132, 1.637, (1.804, 41.3)),  # 1
        (21.174, 0.2, (1.52972, 42.7)),
        (15.721, 1.2, None),
        (27.38, 1.349, (1.804, 44.2)),
        (9.537, 3.051, None),  # 5
        (120.978, 1.1, (1.6968, 55.5)),
        (10.544, d7, None),
        (16.317, 2.51, (1.84666, 23.8)),
        (49.115, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (7.355, 4.857, (1.49839, 81.4)),
        (-36.948, 0.177, None),
        (16.632, 2.019, (1.497, 81.6)),
        (-17.275, 2.02, (1.834, 37.3)),
        (9.369, 0.64, None),  # 15
        (13.748, 2.019, (1.552, 68.6)),
        (-18.593, d17, None),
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
