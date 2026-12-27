"""US8437090B2/example-2: zoom lens, 12 elements, 5.13 to 68.26 mm, f/3.55 to 6.09. RayOptics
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
    1: (5.13, 3.55, 37.53, 0.97, 16.79, 1.9, 5.93, 4.28),
    2: (14.29, 4.56, None, 8.78, 5.54, 2.05, 6.98, 11.92),
    3: (68.26, 6.09, None, 24.55, 0.52, 4.62, 16.94, 7.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.09648, 7.01327e-04, 1.67084e-05, -4.05009e-07, 2.3046e-08),
    12: (-1.13386, 5.16885e-05, -3.63367e-06, 3.63312e-06, -1.6754e-07),
    13: (-142.198, -3.07739e-05, 8.68663e-06, 2.96062e-06, -1.33285e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.105, 0.9, (1.84666, 23.9)),  # 1
        (28.149, 2.5, (1.497, 81.5)),
        (-896.593, 0.2, None),
        (29.174, 1.95, (1.6968, 55.5)),
        (133.477, d5, None),  # 5
        (-107.677, 1.03, (1.85135, 40.1)),
        (5.781, 2.23, None),
        (-25.388, 0.6, (1.804, 46.6)),
        (19.958, 0.2, None),
        (10.787, 1.4, (1.94595, 18)),  # 10
        (48.53, d11, None),
        (8.02, 1.4, (1.58313, 59.4)),
        (-43.077, 0.92, None),
        (0.0, 1.48, None),  # 14: stop
        (14.032, 0.6, (1.94595, 18)),  # 15
        (7.726, 0.37, None),
        (28.459, 1.45, (1.60311, 60.6)),
        (-11.506, d18, None),
        (-21.561, 0.5, (1.48749, 70.2)),
        (34.086, d20, None),  # 20
        (16.262, 2.0, (1.6968, 55.5)),
        (-35.941, 0.6, (1.72825, 28.5)),
        (-616.53, d23, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
