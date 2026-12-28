"""US9958654B2/data-2: zoom lens, 10 elements, 3.29 to 15.96 mm, f/1.79 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d19
    1: (3.29, 1.79, 25.58, 0.63, 7.87, 2.88, 2.76),
    2: (8.13, 1.85, 10.97, 5.21, 3.29, 1.95, 3.69),
    3: (15.96, 1.85, 5.64, 7.79, 0.71, 2.43, 3.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.05005e-03, -7.31739e-05, 9.07374e-06, -7.62482e-07),
    14: (0.0, 8.7454e-04, -2.6977e-05, 0.0, 0.0),
    17: (0.0, -6.97273e-04, 7.97059e-05, -2.48511e-05, 1.76575e-06),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.734, 0.7, (1.95906, 17.5)),  # 1
        (20.253, 2.25, (1.7725, 49.6)),
        (-44.522, 0.15, None),
        (10.096, 1.5, (1.91082, 35.3)),
        (17.216, d5, None),  # 5
        (23.597, 0.45, (1.83481, 42.7)),
        (4.505, 1.95, None),
        (-6.366, 0.45, (1.6968, 55.5)),
        (10.182, 0.73, None),
        (12.705, 0.81, (1.95906, 17.5)),  # 10
        (-455.829, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (4.559, 1.94, (1.76802, 49.2)),
        (-21.988, 0.15, None),
        (10.784, 0.45, (1.80809, 22.8)),  # 15
        (4.101, d16, None),
        (8.435, 1.83, (1.76802, 49.2)),
        (-5.764, 0.45, (1.95906, 17.5)),
        (-13.177, d19, None),
        (0.0, 0.8, (1.51, 60)),  # 20
        (0.0, 1.1, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
