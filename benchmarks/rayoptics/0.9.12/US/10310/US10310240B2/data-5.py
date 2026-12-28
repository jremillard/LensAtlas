"""US10310240B2/data-5: zoom lens, 10 elements, 3.82 to 19.07 mm, f/1.65 to 3.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d2, d10, d16, d18
    1: (3.82, 1.65, 60.2, 0.6, 39.13, 2.29, 2.7),
    2: (11.61, 2.59, 20.9, 20.18, 10.36, 6.09, 8.1),
    3: (19.07, 3.68, 12.9, 18.06, 3.99, 8.87, 13.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.188582, -5.62415e-05, 1.97132e-07, -7.99231e-10, 5.49056e-11),
    12: (0.0, 1.09531e-04, 3.87115e-07, 4.10847e-10, 8.94648e-11),
    16: (1.66483, 9.63946e-05, -4.21155e-07, 2.03346e-08, -2.2322e-10),
}  # fmt: skip


def rows(d2, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.77, 2.94, (1.6968, 55.5)),  # 1
        (30.156, d2, None),
        (27.114, 1.2, (1.8515, 40.8)),
        (11.673, 7.1, None),
        (99.479, 0.9, (1.83481, 42.7)),  # 5
        (13.621, 5.06, None),
        (-25.778, 0.8, (1.59522, 67.7)),
        (184.779, 0.5, None),
        (30.36, 1.84, (1.95906, 17.5)),
        (136.42, d10, None),  # 10
        (12.606, 5.16, (1.55332, 71.7)),
        (-42.128, 2.56, None),
        (0.0, 1.0, None),  # 13: stop
        (14.863, 0.5, (2.00069, 25.5)),
        (8.67, 3.91, (1.4971, 81.6)),  # 15
        (-17.442, d16, None),
        (-114.952, 0.5, (1.60311, 60.6)),
        (7.894, d18, None),
        (19.095, 3.23, (1.497, 81.5)),
        (-17.8, 4.74, None),  # 20
        (0.0, 1.99, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
