"""US8792181B2/example-3: zoom lens, 12 elements, 4.63 to 71 mm, f/3.57 to 7.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (4.63, 3.57, 35.72, 0.61, 17.43, 1.15, 1.64, 7.76),
    2: (24.88, 5.75, 8.85, 13.49, 4.26, 12.96, 0.84, 10.89),
    3: (71.0, 7.92, 3.12, 20.63, 1.47, 21.73, 7.91, 4.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (1.20295, -3.13497e-04, 3.30163e-05, -4.62191e-06, 5.33639e-07),
    13: (0.0, 5.57248e-04, 5.1038e-05, -6.9399e-06, 7.43809e-07),
    17: (0.0, 1.31763e-03, 1.18715e-04, -1.60305e-05, 1.80456e-06),
    18: (-8.47047, -2.95153e-04, 1.25583e-04, -1.2808e-05, 1.42877e-06),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.706, 0.8, (1.84666, 23.9)),  # 1
        (23.739, 3.0, (1.497, 81.5)),
        (342.471, 0.1, None),
        (26.171, 2.0, (1.713, 53.9)),
        (213.11, d5, None),  # 5
        (237.49, 0.42, (1.883, 40.8)),
        (5.44, 3.2, None),
        (-18.921, 0.4, (1.804, 46.6)),
        (46.68, 0.1, None),
        (11.836, 1.29, (1.95906, 17.5)),  # 10
        (37.257, d11, None),
        (8.94, 1.3, (1.62263, 58.2)),
        (-21.027, 1.65, None),
        (0.0, 0.75, None),  # 14: stop
        (17.664, 0.5, (2.00069, 25.5)),  # 15
        (8.138, 0.4, None),
        (-107.353, 1.4, (1.55332, 71.7)),
        (-9.947, d18, None),
        (-560.775, 0.4, (1.883, 40.8)),
        (21.218, d20, None),  # 20
        (13.896, 2.3, (1.7725, 49.6)),
        (-26.822, 0.5, (1.95906, 17.5)),
        (-98.165, d23, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.33, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
