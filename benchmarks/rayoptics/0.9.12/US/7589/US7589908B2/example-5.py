"""US7589908B2/example-5: zoom lens, 11 elements, 4 to 68.21 mm, f/1.85 to 3. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.0, 1.85, 33.83, 0.7, 20.46, 7.61, 4.65),
    2: (15.08, 2.7, 10.08, 13.26, 5.84, 3.11, 9.15),
    3: (68.21, 3.0, 2.25, 21.44, 0.7, 10.42, 1.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.126901, 1.9301e-05, -1.43378e-07, 1.26891e-08),
    13: (-3.77645, 1.74602e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.51, 1.15, (1.84666, 23.9)),  # 1
        (23.512, 4.85, (1.48749, 70.2)),
        (-135.657, 0.15, None),
        (20.748, 3.05, (1.7725, 49.6)),
        (60.159, d5, None),  # 5
        (57.389, 0.7, (1.883, 40.8)),
        (5.314, 2.45, None),
        (-22.65, 0.6, (1.788, 47.4)),
        (12.875, 0.6, None),
        (10.977, 1.4, (1.92286, 18.9)),  # 10
        (76.541, d11, None),
        (10.578, 2.7, (1.54293, 70.5)),
        (-49.75, 1.4, None),
        (0.0, 2.13, None),  # 14: stop
        (39.463, 0.6, (2.0033, 28.3)),  # 15
        (10.885, 0.3, None),
        (19.201, 1.6, (1.7725, 49.6)),
        (-37.845, d18, None),
        (14.69, 2.0, (1.6516, 58.5)),
        (-10.227, 0.55, (1.80809, 22.8)),  # 20
        (-21.532, d21, None),
        (0.0, 2.5, (1.51633, 64.1)),
        (0.0, 2.09, None),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
