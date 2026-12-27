"""US7830616B2/example-5: zoom lens, 6 elements, 6.57 to 18.57 mm, f/3.3 to 6.2. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.57, 3.3, 33.4, 9.45, 3.74, 2.73),
    2: (11.04, 4.4, None, 3.92, 7.97, 2.53),
    3: (18.57, 6.2, None, 0.62, 14.74, 2.2),
}

ASPHERES = {  # surface: K, A4, A6
    6: (1.41, -1.5319e-03, -8.2415e-05),
    11: (0.0, 8.4264e-04, -6.4977e-06),
    12: (0.0, 1.5279e-03, -1.7951e-05),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (132.2275, 0.8, (1.755, 52.3)),  # 1
        (6.6364, 1.6, None),
        (7.1306, 1.2, (1.8467, 23.8)),
        (9.7228, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (5.8019, 1.2, (1.6935, 53.2)),
        (-32.3534, 0.1, None),
        (5.5006, 1.3, (1.7292, 54.7)),
        (37.8261, 0.7, (1.7552, 27.5)),
        (3.0545, d10, None),  # 10
        (44.5185, 2.2, (1.5327, 56.2)),
        (-9.5712, d12, None),
        (0.0, 0.3, (1.5444, 70.5)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.5163, 64.1)),  # 15
        (0.0, 0.6, None),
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
