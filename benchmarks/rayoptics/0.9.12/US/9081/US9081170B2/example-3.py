"""US9081170B2/example-3: zoom lens, 13 elements, 3.8 to 38 mm, f/1.8 to 3. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d21, d24
    1: (3.8, 1.8, 38.29, 0.75, 22.47, 10.45, 1.73, 3.46, 5.22),
    2: (9.51, 2.69, None, 9.9, 13.33, 6.7, 5.48, 5.51, 3.18),
    3: (38.0, 3.0, None, 20.72, 2.5, 2.33, 9.86, 4.17, 4.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.201319, -6.62594e-05, 3.81953e-06, -8.8787e-08),
    13: (0.00128488, -1.06484e-04, 3.28848e-07, -5.96025e-09),
    14: (3.61267, 1.53763e-04, 4.38509e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.055, 1.35, (1.84666, 23.9)),  # 1
        (29.662, 4.59, (1.60311, 60.6)),
        (-302.015, 0.18, None),
        (24.67, 2.4, (1.7725, 49.6)),
        (67.257, d5, None),  # 5
        (-186.802, 0.8, (1.85135, 40.1)),
        (6.995, 3.23, None),
        (-18.143, 0.55, (1.6968, 55.5)),
        (39.328, 0.93, None),
        (21.495, 1.55, (1.94595, 18)),  # 10
        (2692.752, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.678, 4.44, (1.58313, 59.4)),
        (-29.078, 1.42, None),
        (49.086, 0.55, (1.76182, 26.5)),  # 15
        (8.834, 0.67, None),
        (12.749, 2.75, (1.59282, 68.6)),
        (-22.958, d18, None),
        (-34.276, 0.65, (1.65844, 50.9)),
        (11.509, 0.9, (1.94595, 18)),  # 20
        (14.671, d21, None),
        (12.682, 0.5, (2.00272, 19.3)),
        (7.479, 2.91, (1.804, 46.6)),
        (-39.827, d24, None),
        (0.0, 1.8, (1.51633, 64.1)),  # 25
        (0.0, 0.5, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
