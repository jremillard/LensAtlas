"""US9964743B2/embodiment-6: zoom lens, 13 elements, 4 to 7.68 mm, f/1.5 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d21, d24
    1: (4.0, 1.5, 36.87, 0.55, 33.87, 10.62, 3.83),
    2: (35.92, 2.8, 4.77, 23.9, 7.92, 3.48, 13.56),
    3: (120.0, 4.0, 1.43, 29.74, 1.75, 14.09, 3.28),
    4: (7.68, 1.8, 21.33, 9.31, 22.04, 10.38, 7.14),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.267885, -4.34584e-05, -3.63169e-08, -8.40707e-10),
    17: (1.89767, 4.53309e-05, -1.54397e-08, 0.0),
    22: (-3.60972, 2.53831e-04, -7.90455e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (63.257, 1.25, (1.85478, 24.8)),  # 1
        (37.826, 5.95, (1.497, 81.5)),
        (294.5, 0.15, None),
        (40.078, 4.24, (1.59522, 67.7)),
        (159.339, 0.1, None),  # 5
        (33.266, 3.11, (1.59522, 67.7)),
        (72.907, d7, None),
        (117.835, 0.45, (2.001, 29.1)),
        (6.904, 3.58, None),
        (-25.819, 0.4, (1.91082, 35.3)),  # 10
        (27.286, 0.12, None),
        (14.106, 3.01, (1.95906, 17.5)),
        (-18.607, 0.4, (2.001, 29.1)),
        (68.948, d14, None),
        (0.0, 0.34, None),  # 15: stop
        (14.327, 3.52, (1.58313, 59.4)),
        (-35.03, 0.06, None),
        (9.311, 2.96, (1.72916, 54.7)),
        (90.528, 0.89, None),
        (57.178, 0.55, (1.85478, 24.8)),  # 20
        (6.372, d21, None),
        (11.103, 2.15, (1.55332, 71.7)),
        (-29.385, 0.5, (1.85478, 24.8)),
        (-46.711, d24, None),
        (0.0, 1.44, (1.515, 70)),  # 25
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
