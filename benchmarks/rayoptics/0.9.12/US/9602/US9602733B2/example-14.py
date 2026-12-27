"""US9602733B2/example-14: zoom lens, 10 elements, 12.62 to 36.34 mm, f/2.86 to 5.17. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (12.62, 2.86, 46.05, 19.87, 1.5, 2.94),
    2: (21.72, 3.78, None, 7.61, 4.1, 8.64),
    3: (36.34, 5.17, None, 0.3, 8.12, 15.89),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 2.33547e-06, -1.51329e-07),
    4: (0.0, -1.61652e-05, -1.76376e-07),
    7: (0.0, -3.83243e-05, 0.0),
    8: (0.0, 6.69603e-06, 1.11614e-07),
    16: (0.0, -1.0194e-04, -6.25158e-07),
    17: (0.0, -3.2103e-05, -1.10392e-06),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.0, 0.9, (1.91082, 35.25)),  # 1
        (12.991, 5.25, None),
        (-39.482, 0.8, (1.59201, 67.02)),
        (94.022, 0.52, None),
        (41.845, 2.5, (1.92286, 18.9)),  # 5
        (-1238.605, d6, None),
        (13.943, 2.77, (1.58313, 59.38)),
        (-120.649, 2.0, None),
        (0.0, 1.0, None),  # 9: stop
        (15.051, 2.0, (1.66998, 39.27)),  # 10
        (25.0, 1.0, (1.80518, 25.42)),
        (10.003, 1.41, None),
        (17.25, 2.5, (1.8061, 40.92)),
        (-15.568, 1.0, (1.84666, 23.78)),
        (-117.92, d15, None),  # 15
        (46.691, 1.0, (1.85135, 40.1)),
        (14.483, d17, None),
        (-38.544, 3.04, (1.83481, 42.71)),
        (-20.0, 12.34, None),
        (0.0, 2.66, (1.51633, 64.14)),  # 20
        (0.0, 1.0, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
