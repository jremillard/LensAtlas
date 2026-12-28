"""US9377606B2/example-2: zoom lens, 14 elements, 11.3 to 17.46 mm, f/4.64 to 5.69. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d10, d26
    1: (11.3, 4.64, 50.34, 14.37, 35.0),
    2: (15.06, 5.28, 42.15, 5.35, 42.24),
    3: (17.46, 5.69, 37.98, 1.62, 46.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.475949, -2.14159e-05, -6.6061e-08, -2.73069e-10, 1.0312e-12, -4.58549e-15),
    26: (0.0, 6.77849e-06, -2.381e-07, 6.64682e-09, -1.14977e-10, 6.72515e-13),
}  # fmt: skip


def rows(d10, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (67.024, 2.0, (1.51633, 64.1)),  # 1
        (19.596, 0.07, None),
        (19.534, 2.2, (1.52996, 55.8)),
        (12.851, 15.0, None),
        (36.072, 0.9, (1.83481, 42.7)),  # 5
        (10.799, 5.36, None),
        (-18.784, 0.8, (1.59522, 67.7)),
        (-77.361, 0.15, None),
        (30.49, 3.06, (1.72047, 34.7)),
        (-43.008, d10, None),  # 10
        (-46.868, 1.05, (1.48749, 70.2)),
        (-28.621, 1.55, None),
        (22.743, 0.8, (1.83481, 42.7)),
        (9.162, 3.16, (1.54814, 45.8)),
        (-29.837, 2.05, None),  # 15
        (0.0, 3.38, None),  # 16: stop
        (-16.362, 0.8, (1.91082, 35.3)),
        (15.294, 2.91, (1.72151, 29.2)),
        (-21.362, 0.19, None),
        (22.594, 3.25, (1.497, 81.5)),  # 20
        (-15.93, 1.3, None),
        (84.915, 0.8, (1.91082, 35.3)),
        (29.661, 3.57, None),
        (146.421, 0.9, (1.91082, 35.3)),
        (12.713, 6.08, (1.58313, 59.4)),  # 25
        (-21.551, d26, None),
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
