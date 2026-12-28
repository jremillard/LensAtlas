"""US8824059B2/table-17: zoom lens, 7 elements, 5.14 to 14.66 mm, f/2.8 to 4.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d6, d14, d18
    1: (5.14, 2.8, 45.9, 4.804, 21.942, 8.092, 0.528961),
    2: (10.01, 3.7, 25.4, 3.73, 5.943, 13.784, 0.527764),
    3: (14.66, 4.6, 17.8, 3.467, 0.915, 19.093, 0.529208),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -1.322e-04, -2.369e-07, -9.911e-09),
    8: (0.0, -1.055e-04, -2.717e-06, 0.0),
    9: (0.0, 6.189e-04, -1.329e-05, 3.035e-07),
    13: (0.0, 1.117e-03, -1.573e-05, 0.0),
    14: (0.0, 7.728e-04, 1.441e-05, 0.0),
}  # fmt: skip


def rows(d4, d6, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (73.182, 1.1, (1.804, 46.6)),  # 1
        (10.719, 4.324, None),
        (68.345, 1.2, (1.7725, 42.8)),
        (10.0, d4, None),
        (17.611, 2.618, (1.84666, 23.8)),  # 5
        (99.577, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (7.086, 5.452, (1.51103, 78.7)),
        (-22.847, 0.224, None),
        (17.191, 2.03, (1.497, 81.6)),  # 10
        (-15.017, 2.02, (1.834, 37.3)),
        (6.41, 0.748, None),
        (9.558, 2.296, (1.552, 65.6)),
        (-18.873, d14, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 15
        (0.0, 0.62, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d18, None),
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
