"""US9715092B2/embodiment-3: zoom lens, 10 elements, 1.88 to 7.5 mm, f/1.6 to 3.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18
    1: (1.88, 1.6, 81.05, 19.35, 1.5, 1.53),
    2: (3.09, 1.99, 80.99, 9.68, 3.51, 2.55),
    3: (7.5, 3.5, 30.71, 1.5, 7.12, 10.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.60393, -6.92722e-05, -1.14491e-06, 6.40109e-08, -1.62662e-09),
    11: (0.0, 2.14069e-04, -1.41998e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.154, 1.0, (1.7725, 49.6)),  # 1
        (11.089, 3.12, None),
        (25.416, 0.7, (1.7725, 49.6)),
        (6.505, 8.22, None),
        (-15.443, 0.4, (1.72916, 54.7)),  # 5
        (17.588, 0.15, None),
        (15.031, 1.41, (1.95906, 17.5)),
        (74.562, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (11.626, 5.81, (1.6935, 53.2)),  # 10
        (-34.115, 1.57, None),
        (49.436, 0.4, (1.84666, 23.8)),
        (9.584, 2.49, (1.497, 81.5)),
        (-13.77, 0.15, None),
        (-269.774, 1.08, (1.497, 81.5)),  # 15
        (-17.814, d16, None),
        (-48.004, 0.7, (1.7725, 49.6)),
        (53.579, d18, None),
        (16.426, 1.95, (1.497, 81.5)),
        (-29.481, 2.0, None),  # 20
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.5, None),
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
