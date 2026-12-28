"""US9958654B2/data-5: zoom lens, 10 elements, 2.77 to 13.43 mm, f/1.7 to 1.78. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d19
    1: (2.77, 1.7, 29.62, 0.52, 6.89, 1.79, 2.81),
    2: (7.04, 1.84, 12.6, 4.48, 2.93, 1.04, 3.56),
    3: (13.43, 1.78, 6.69, 6.71, 0.7, 1.29, 3.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -8.86159e-04, -7.29559e-05, -3.33828e-06, 2.56347e-07),
    15: (0.0, -8.55322e-04, 1.87145e-04, -1.71454e-05, 2.49834e-06),
    16: (0.0, 1.87063e-03, -1.60206e-05, 2.64238e-05, -6.84566e-07),
}  # fmt: skip


def rows(d5, d11, d14, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.084, 0.6, (1.95906, 17.5)),  # 1
        (12.225, 2.77, (1.7725, 49.6)),
        (79.426, 0.15, None),
        (11.052, 1.82, (1.91082, 35.3)),
        (29.345, d5, None),  # 5
        (31.941, 0.35, (1.83481, 42.7)),
        (3.656, 2.04, None),
        (-10.025, 0.3, (1.59522, 67.7)),
        (6.69, 0.6, None),
        (6.708, 0.81, (1.95906, 17.5)),  # 10
        (13.925, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (4.843, 1.2, (1.6935, 53.2)),
        (6.403, d14, None),
        (7.051, 2.73, (1.6935, 53.2)),  # 15
        (-8.235, 0.62, None),
        (-31.782, 0.3, (1.95906, 17.5)),
        (7.847, 1.6, (1.7725, 49.6)),
        (-9.863, d19, None),
        (0.0, 0.8, (1.51, 60)),  # 20
        (0.0, 1.1, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
