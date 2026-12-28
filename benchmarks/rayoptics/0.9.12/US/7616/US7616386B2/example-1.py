"""US7616386B2/example-1: zoom lens, 11 elements, 5 to 48.3 mm, f/1.85 to 3.01. RayOptics 0.9.12.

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
    1: (5.0, 1.85, 27.83, 0.7, 16.47378, 4.31536, 5.25699),
    2: (20.3823, 2.7, 7.38, 12.12237, 5.05141, 2.39985, 7.17251),
    3: (48.2999, 3.01, 3.13, 16.13564, 1.03814, 7.2732, 2.29916),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.274483, -1.79594e-04, -2.82547e-06),
    17: (-2.26672, 1e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.94323, 1.1, (1.92286, 20.9)),  # 1
        (24.87922, 3.4, (1.83, 59)),
        (-311.66846, 0.17, None),
        (16.91453, 2.1, (1.651597, 58.6)),
        (29.24701, d5, None),  # 5
        (63.67081, 0.7, (1.882997, 40.8)),
        (5.89294, 2.25, None),
        (-21.44479, 0.6, (1.603112, 60.6)),
        (11.64233, 0.75, None),
        (10.52093, 1.3, (1.92286, 18.9)),  # 10
        (28.99573, d11, None),
        (8.44269, 2.2, (1.6935, 53.2)),
        (45.79602, 1.3, None),
        (0.0, 2.2, None),  # 14: stop
        (97.99307, 0.6, (1.761821, 26.5)),  # 15
        (8.3741, 0.3, None),
        (12.47224, 1.75, (1.583126, 59.4)),
        (-27.34674, d18, None),
        (12.29636, 2.7, (1.772499, 49.6)),
        (-12.20927, 0.6, (1.84666, 23.9)),  # 20
        (-60.76956, d21, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.71844, None),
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
