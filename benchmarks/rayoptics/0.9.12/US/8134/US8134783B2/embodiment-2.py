"""US8134783B2/embodiment-2: zoom lens, 10 elements, 3.62 to 72.39 mm, f/1.85 to 3.5. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d19
    1: (3.62, 1.85, 28.89, 0.55, 22.22, 5.64, 6.64),
    2: (9.89, 2.2, 11.43, 10.63, 12.13, 3.07, 9.22),
    3: (72.39, 3.5, 1.58, 20.72, 2.05, 9.43, 2.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.541383, -1.52169e-05, -1.89205e-07, 9.8985e-09),
    14: (-32.1918, 2.03935e-04, -2.22126e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.369, 1.2, (1.8466, 23.4)),  # 1
        (22.958, 4.69, (1.60311, 60.6)),
        (-264.248, 0.2, None),
        (20.207, 2.71, (1.6968, 55.5)),
        (51.401, d5, None),  # 5
        (27.518, 0.8, (1.883, 40.8)),
        (6.535, 2.28, None),
        (-17.635, 0.6, (1.804, 46.6)),
        (7.145, 0.86, None),
        (9.172, 1.5, (1.92286, 18.9)),  # 10
        (39.382, d11, None),
        (0.0, 1.56, None),  # 12: stop
        (6.897, 3.03, (1.58313, 59.4)),
        (-43.01, 0.15, None),
        (10.827, 0.7, (1.84666, 23.8)),  # 15
        (6.232, d16, None),
        (12.586, 2.96, (1.48749, 70.2)),
        (-5.717, 0.6, (1.8061, 33.3)),
        (-9.733, d19, None),
        (0.0, 2.0, (1.51633, 64.1)),  # 20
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
