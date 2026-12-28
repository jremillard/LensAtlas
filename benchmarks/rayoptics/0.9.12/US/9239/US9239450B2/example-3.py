"""US9239450B2/example-3: zoom lens, 10 elements, 2.15 to 41.33 mm, f/1.85 to 3.4. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d20
    1: (2.15, 1.85, 35.81, 0.65, 21.29, 5.32, 5.32),
    2: (4.14, 2.39, 17.18, 7.51, 14.44, 4.28, 6.36),
    3: (41.33, 3.4, 1.59, 20.24, 1.7, 4.17, 6.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-5.11436, 2.9201e-04, -4.95346e-06, -4.82938e-08, 0.0),
    16: (-0.464721, 1.40584e-04, -1.28735e-05, 2.44096e-06, -1.10622e-07),
    17: (-14.6136, 2.72469e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d15, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.043, 1.0, (1.84666, 23.9)),  # 1
        (20.457, 0.0, None),
        (20.457, 3.4, (1.60311, 60.6)),
        (-408.794, 0.2, None),
        (20.317, 1.85, (1.804, 46.6)),  # 5
        (62.895, d6, None),
        (121.383, 0.5, (1.883, 40.8)),
        (4.776, 2.3, None),
        (-14.967, 0.5, (1.804, 46.6)),
        (10.483, 0.46, None),  # 10
        (9.625, 1.42, (1.92286, 18.9)),
        (104.343, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (10.66, 1.7, (1.58313, 59.4)),
        (44.597, d15, None),  # 15
        (8.646, 1.98, (1.58313, 59.4)),
        (-43.414, 0.22, None),
        (16.689, 0.5, (1.80518, 25.4)),
        (4.515, 2.67, (1.51742, 52.4)),
        (-18.901, d20, None),  # 20
        (0.0, 1.3, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
