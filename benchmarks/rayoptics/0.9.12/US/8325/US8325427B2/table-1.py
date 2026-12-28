"""US8325427B2/table-1: zoom lens, 7 elements, 3.5 to 10 mm, f/1.9 to 3.2. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d7, d16
    1: (3.5, 1.9, 58.4, 13.647, 7.837, 3.802471),
    2: (5.9, 2.2, 33.1, 3.976, 5.315, 6.324213),
    3: (10.0, 3.2, 19.4, 0.994, 1.007, 10.63099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.516, -1.547e-04, 6.99e-06, -1.918e-06, 6.945e-08, 5.57e-10),
    14: (29.412, 5.734e-04, -1.424e-05, 6.845e-06, -7.4e-07, 2.65e-08),
}  # fmt: skip


def rows(d6, d7, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.312, 1.0, (1.788, 47.5)),  # 1
        (7.675, 4.59, None),
        (-38.676, 0.9, (1.7725, 49.6)),
        (12.038, 0.607, None),
        (12.59, 2.652, (1.80518, 25.5)),  # 5
        (1010.743, d6, None),
        (0.0, d7, None),  # 7: stop
        (17.929, 1.52, (1.7725, 49.6)),
        (-38.828, 0.1, None),
        (7.264, 3.105, (1.54814, 45.8)),  # 10
        (-17.611, 3.8, (1.84666, 23.8)),
        (6.274, 1.651, None),
        (8.897, 2.529, (1.7, 54.2)),
        (-26.122, 1.26, None),
        (0.0, 1.0, (1.5168, 64.2)),  # 15
        (0.0, d16, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
