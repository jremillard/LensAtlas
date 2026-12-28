"""US9715092B2/embodiment-9: zoom lens, 10 elements, 1.64 to 8.17 mm, f/1.6 to 3.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20
    1: (1.64, 1.6, None, 26.49, 1.5, 3.39),
    2: (2.74, 1.9, None, 14.07, 5.63, 2.92),
    3: (8.17, 3.5, 28.42, 1.5, 23.45, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.10317, -3.48328e-05, -7.57643e-07, 2.53453e-08, -2.98498e-10),
    11: (0.0, 1.11596e-04, -2.20679e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.555, 1.1, (1.788, 47.4)),  # 1
        (11.384, 4.43, None),
        (30.855, 0.75, (1.788, 47.4)),
        (6.896, 6.97, None),
        (-24.295, 0.45, (1.755, 52.3)),  # 5
        (14.538, 0.14, None),
        (12.958, 1.77, (1.95906, 17.5)),
        (48.972, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (12.525, 4.76, (1.6935, 53.2)),  # 10
        (144.132, 3.54, None),
        (31.445, 0.4, (1.84666, 23.8)),
        (9.982, 2.68, (1.497, 81.5)),
        (-20.051, 0.15, None),
        (32.875, 1.3, (1.497, 81.5)),  # 15
        (-30.642, d16, None),
        (-29.109, 0.7, (1.7725, 49.6)),
        (-128.985, 1.02, None),
        (13.103, 2.08, (1.497, 81.5)),
        (-41.284, d20, None),  # 20
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.5, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
