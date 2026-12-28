"""US9958654B2/data-6: zoom lens, 10 elements, 2.77 to 13.44 mm, f/1.69 to 1.75. RayOptics 0.9.12.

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
    1: (2.77, 1.69, 29.62, 0.5, 6.95, 2.11, 2.88),
    2: (7.13, 1.84, 12.46, 4.5, 2.95, 1.35, 3.64),
    3: (13.44, 1.75, 6.69, 6.75, 0.7, 1.76, 3.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -1.48044e-03, -2.76028e-05, -1.12491e-05, 3.42769e-07),
    16: (0.0, -1.25215e-03, 1.54876e-04, -3.90152e-05, 7.59898e-06),
    17: (0.0, 1.46625e-03, 1.86929e-04, -5.88336e-05, 1.03057e-05),
}  # fmt: skip


def rows(d6, d12, d15, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.889, 0.6, (1.95906, 17.5)),  # 1
        (12.411, 0.41, None),
        (13.052, 2.52, (1.72916, 54.7)),
        (135.45, 0.15, None),
        (11.165, 1.88, (1.91082, 35.3)),  # 5
        (37.394, d6, None),
        (37.584, 0.35, (1.83481, 42.7)),
        (3.744, 1.94, None),
        (-9.743, 0.3, (1.59522, 67.7)),
        (6.983, 0.6, None),  # 10
        (7.029, 0.8, (1.95906, 17.5)),
        (15.544, d12, None),
        (0.0, 0.0, None),  # 13: stop
        (3.84, 1.79, (1.6935, 53.2)),
        (4.127, d15, None),  # 15
        (6.158, 1.54, (1.6935, 53.2)),
        (-6.88, 0.73, None),
        (-11.247, 0.3, (1.95906, 17.5)),
        (12.353, 1.56, (1.7725, 49.6)),
        (-7.805, d20, None),  # 20
        (0.0, 0.8, (1.51, 60)),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
