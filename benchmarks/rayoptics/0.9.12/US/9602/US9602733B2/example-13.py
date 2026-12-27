"""US9602733B2/example-13: zoom lens, 9 elements, 14.35 to 40.95 mm, f/3.64 to 5.83. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15
    1: (14.35, 3.64, 41.635, 17.37, 4.5, 4.0),
    2: (24.24, 4.45, None, 6.14, 9.23, 5.5),
    3: (40.95, 5.83, None, 0.6, 13.08, 14.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.07603e-05, 8.22641e-07, -3.03419e-09),
    4: (0.0, 3.78781e-05, 9.17467e-07, -1.04299e-09),
    7: (0.0, -6.25297e-05, -3.77391e-07, -1.26726e-08),
    13: (0.0, 1.31616e-04, 1.24879e-06, 3.14782e-08),
    15: (0.0, 7.80282e-05, -1.17984e-06, 0.0),
    17: (0.0, -1.75007e-06, 5.75761e-09, -3.96356e-11),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.889, 0.8, (1.883, 40.76)),  # 1
        (13.101, 3.5, None),
        (-76.255, 0.5, (1.854, 40.39)),
        (37.934, 0.2, None),
        (15.214, 1.5, (1.94595, 17.98)),  # 5
        (26.122, d6, None),
        (8.154, 2.4, (1.76802, 49.24)),
        (11.279, 0.6, (1.8081, 22.76)),
        (8.606, 2.0, None),
        (0.0, 1.0, None),  # 10: stop
        (14.609, 0.4, (1.8081, 22.76)),
        (8.383, 2.7, (1.76802, 49.24)),
        (-69.528, d13, None),
        (36.433, 0.4, (1.58313, 59.38)),
        (12.312, d15, None),  # 15
        (-25.221, 2.8, (1.76802, 49.24)),
        (-16.102, 12.0, None),
        (0.0, 3.0, (1.51633, 64.14)),
        (0.0, 0.65, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
