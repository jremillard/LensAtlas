"""US8085477B2/example-6: zoom lens, 7 elements, 5 to 14.334 mm, f/2.82 to 5.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d15
    1: (4.99998, 2.8179, 32.6, 8.59361, 2.6, 2.1, 0.38121),
    2: (8.78989, 3.8485, None, 3.79827, 6.10474, 1.7338, 0.37995),
    3: (14.33392, 5.1499, None, 0.8, 10.32345, 1.97877, 0.37987),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0096, 0.0, 4.395e-05, -9.9585e-07),
    3: (-1.8372, -1.5697e-04, 5.5163e-05, 6.1396e-08),
    5: (-2.3593, 3.7665e-03, 1.8088e-04, 6.46e-05),
    6: (-15.7369, 2.2973e-03, 3.5664e-04, 8.2212e-05),
    11: (0.0, 5.9653e-04, -1.1878e-05, 0.0),
    12: (0.0, -1.7882e-03, 3.1137e-05, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-9.3178, 0.51, (1.48749, 70.23)),  # 1
        (8.3, 0.4693, (1.63494, 23.22)),
        (14.2906, d3, None),
        (0.0, -0.2, None),  # 4: stop
        (4.1436, 1.25, (1.76802, 49.24)),  # 5
        (-33.5907, 0.2, None),
        (6.4435, 0.9, (1.883, 40.76)),
        (55.9101, 0.4, (1.84666, 23.78)),
        (2.9099, d9, None),
        (-86.6892, 1.7, (1.8061, 40.92)),  # 10
        (-6.839, d11, None),
        (-10.0, 0.5, (1.52542, 55.78)),
        (-26.0, 0.2, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, d15, None),  # 15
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
