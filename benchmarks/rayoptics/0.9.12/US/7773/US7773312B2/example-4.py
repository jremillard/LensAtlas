"""US7773312B2/example-4: zoom lens, 7 elements, 4.69 to 22.76 mm, f/2.79 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.69, 2.79, 37.31, 13.29, 4.03, 3.67),
    2: (13.38, 4.81, 14.94, 3.05, 14.64, 2.17),
    3: (22.76, 7.0, 8.92, 0.76, 25.25, 0.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-10.9498, -1.04678e-04, 1.12939e-08, 7.6963e-08, -7.10839e-10),
    2: (-2.74281, 1.96745e-03, -5.11685e-05, 1.40415e-06, -1.05844e-09),
    6: (-0.254664, -2.37845e-04, 1.45202e-06, -6.74053e-07, 0.0),
    12: (-13.0561, 1.02781e-04, -4.3829e-06, 7.72529e-08, 0.0),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.612, 1.35, (1.84862, 40)),  # 1
        (5.028, 2.0, None),
        (8.068, 1.33, (1.94595, 18)),
        (12.04, d4, None),
        (0.0, -0.49, None),  # 5: stop
        (4.025, 1.87, (1.80447, 40.9)),
        (7.339, 0.6, (1.71736, 29.5)),
        (3.374, 0.51, None),
        (8.437, 0.5, (1.84666, 23.9)),
        (4.287, 2.02, (1.741, 52.6)),  # 10
        (-19.762, d11, None),
        (23.127, 1.35, (1.62299, 58.2)),
        (89.039, d13, None),
        (0.0, 0.72, (1.51633, 64.1)),
        (0.0, 0.39, None),  # 15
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
