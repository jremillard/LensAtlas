"""US8873158B2/embodiment-2: zoom lens, 7 elements, 3.71 to 23 mm, f/2.73 to 6.96. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (3.71, 2.73, 48.4, 16.43, 3.24, 3.18),
    2: (11.38, 4.72, 19.36, 3.59, 12.14, 3.1),
    3: (23.0, 6.96, 9.65, 0.45, 25.49, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (28.574, 4.88252e-05, 2.26281e-06, -2.20405e-08, 3.86222e-11, 6.15933e-13),
    2: (-2.12045, 1.13127e-03, -1.43808e-05, 5.91585e-07, -6.9987e-09, -9.44669e-11),
    5: (-0.18734, -2.68563e-04, -6.31462e-06, 1.13177e-07, -1.92335e-08, 0.0),
    13: (-86.9856, -3.2162e-05, -9.7485e-06, 4.74513e-07, -8.69199e-09, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-44.832, 1.0, (1.85135, 40.1)),  # 1
        (5.532, 1.71, None),
        (9.187, 1.7, (2.14352, 17.8)),
        (15.592, d4, None),
        (5.84, 1.5, (1.84954, 40.1)),  # 5
        (39.435, 0.2, None),
        (7.635, 1.3, (1.804, 46.6)),
        (-24.443, 0.4, (2.00069, 25.5)),
        (4.418, 0.81, None),
        (30.828, 1.0, (1.7725, 49.6)),  # 10
        (-12.982, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (-57.286, 1.6, (1.85135, 40.1)),
        (-15.718, d14, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 15
        (0.0, 0.4, None),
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
