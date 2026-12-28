"""US8681432B2/example-2: zoom lens, 10 elements, 18.15 to 68.98 mm, f/2.91 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d17, d19
    1: (18.15, 2.91, 33.4, 1.63, 29.49, 14.6, 8.42),
    2: (36.13, 4.12, 20.63, 10.57, 12.7, 31.52, 4.39),
    3: (68.98, 6.0, 11.15, 23.08, 1.16, 44.6, 4.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.725609, -3.17517e-05, -3.07295e-07, 4.77829e-09, -1.06641e-10),
    11: (27263400000.0, 7.95989e-05, -1.44775e-06, 0.0, 0.0),
    12: (5.66199, -7.86793e-06, -1.53476e-06, -1.25669e-08, 0.0),
    18: (0.0, 2.85271e-06, 6.84413e-09, -1.22411e-11, -9.84034e-15),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.908, 1.85, (1.84666, 23.8)),  # 1
        (37.323, 5.95, (1.7725, 49.6)),
        (231.928, d3, None),
        (1035.087, 1.62, (1.883, 40.8)),
        (17.968, 7.23, None),  # 5
        (-69.079, 1.22, (1.6968, 55.5)),
        (41.351, 0.44, None),
        (30.195, 4.42, (1.84666, 23.8)),
        (-836.949, d9, None),
        (16.989, 4.73, (1.7725, 49.6)),  # 10
        (0.0, 0.12, None),
        (21.813, 3.81, (1.854, 40.4)),
        (-95.861, 0.58, (1.78472, 25.7)),
        (10.701, 1.76, None),
        (-49.698, 2.47, (1.56907, 71.3)),  # 15
        (-26.22, 1.16, None),
        (0.0, d17, None),  # 17: stop
        (139.279, 4.19, (1.6779, 55.3)),
        (-67.944, d19, None),
        (0.0, 2.3, (1.51633, 64.1)),  # 20
        (0.0, 1.47, (1.51633, 64.1)),
        (0.0, 2.48, None),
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
