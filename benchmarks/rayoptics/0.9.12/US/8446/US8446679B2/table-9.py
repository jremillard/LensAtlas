"""US8446679B2/table-9: zoom lens, 8 elements, 18.6 to 52.99 mm, f/3.6 to 6.7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18
    1: (18.6, 3.6, 43.0, 13.529, 7.464, 3.617, 0.999852),
    2: (28.0, 4.9, 28.5, 8.613, 4.095, 14.826, 1.000383),
    3: (52.99, 6.7, 15.2, 2.0, 1.0, 40.651, 1.00736),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -6.45e-05, 3.34e-07, 0.0),
    10: (0.0, 3.484e-05, 3.835e-07, 0.0),
    11: (0.0, 2.09e-05, 3.044e-07, 0.0),
    14: (0.0, -5.136e-05, -2.85e-07, -3.297e-10),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (436.154, 1.2, (1.618, 63.4)),  # 1
        (12.09, 3.223, None),
        (14.679, 2.275, (1.84666, 23.8)),
        (21.358, d4, None),
        (0.0, 2.55, None),  # 5: stop
        (15.119, 5.946, (1.497, 81.6)),
        (-12.709, 3.801, (1.90366, 31.3)),
        (-42.498, 1.13, None),
        (58.643, 3.725, (1.59201, 67)),
        (-16.736, d10, None),  # 10
        (35.815, 1.5, (1.52538, 56.3)),
        (15.48, 3.177, None),
        (-37.301, 2.498, (1.60641, 27.2)),
        (-20.712, 2.579, None),
        (-10.047, 1.2, (1.60311, 60.7)),  # 15
        (-26.977, d16, None),
        (0.0, 2.0, (1.51633, 64.1)),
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
