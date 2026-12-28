"""US8107171B2/embodiment-2: zoom lens, 12 elements, 4.1 to 49.2 mm, f/3.32 to 6.09. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (4.1, 3.32, 44.06, 0.7, 17.68, 0.5, 2.08, 5.85),
    2: (13.85, 4.64, 15.48, 12.38, 4.21, 1.06, 4.34, 10.21),
    3: (49.2, 6.09, 4.44, 28.41, 0.5, 0.7, 16.95, 7.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.20106, 6.85364e-04, 7.17245e-06, -4.3688e-08, 1.0984e-09),
    12: (-0.975517, 3.91334e-05, 3.84575e-06, 2.18563e-08, 2.82694e-07),
    13: (-108.163, -5.59344e-05, 3.70488e-05, -2.66289e-06, 4.33412e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.074, 1.0, (1.84666, 23.9)),  # 1
        (32.302, 3.2, (1.497, 81.5)),
        (360.632, 0.2, None),
        (30.037, 2.6, (1.6968, 55.5)),
        (117.051, d5, None),  # 5
        (-208.724, 1.03, (1.85135, 40.1)),
        (5.185, 3.33, None),
        (-99.402, 0.6, (1.804, 46.6)),
        (27.189, 0.2, None),
        (11.929, 1.4, (1.94595, 18)),  # 10
        (39.178, d11, None),
        (7.196, 1.3, (1.58313, 59.4)),
        (-29.56, 1.0, None),
        (0.0, 1.0, None),  # 14: stop
        (14.252, 0.6, (1.92286, 18.9)),  # 15
        (7.037, 0.4, None),
        (411.445, 1.2, (1.60311, 60.6)),
        (-7.895, d18, None),
        (-38.702, 0.5, (1.48749, 70.2)),
        (16.344, d20, None),  # 20
        (14.606, 2.0, (1.6968, 55.5)),
        (-27.378, 0.6, (1.84666, 23.9)),
        (186.352, d23, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.4, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
