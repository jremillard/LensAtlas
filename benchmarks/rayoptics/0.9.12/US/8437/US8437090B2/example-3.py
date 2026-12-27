"""US8437090B2/example-3: zoom lens, 11 elements, 4.4 to 50.75 mm, f/3.58 to 6.09. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d22
    1: (4.4, 3.58, 43.44, 0.7, 17.29, 1.0, 1.09, 7.21),
    2: (14.86, 5.03, None, 12.08, 4.88, 2.36, 2.13, 12.07),
    3: (50.75, 6.09, None, 27.83, 1.02, 4.21, 9.62, 8.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.10287, 6.93044e-04, 1.62873e-05, -3.39845e-07, 1.85149e-08),
    12: (-1.40191, 6.64943e-05, 3.39935e-06, 3.8562e-07, 2.94359e-08),
    13: (-123.906, -4.48665e-05, 1.2454e-05, 6.51078e-08, 4.76659e-08),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.718, 1.0, (1.84666, 23.9)),  # 1
        (28.35, 3.0, (1.497, 81.5)),
        (270.615, 0.1, None),
        (37.07, 2.0, (1.6968, 55.5)),
        (198.718, d5, None),  # 5
        (-19399.678, 1.03, (1.85135, 40.1)),
        (5.891, 2.84, None),
        (-35.292, 0.6, (1.804, 46.6)),
        (19.252, 0.2, None),
        (10.873, 1.4, (1.94595, 18)),  # 10
        (38.1, d11, None),
        (7.535, 1.4, (1.58313, 59.4)),
        (-39.703, 0.92, None),
        (0.0, 1.48, None),  # 14: stop
        (16.098, 0.6, (1.94595, 18)),  # 15
        (7.574, 0.29, None),
        (29.633, 1.45, (1.60311, 60.6)),
        (-9.543, d18, None),
        (-25.546, 0.5, (1.48749, 70.2)),
        (21.446, d20, None),  # 20
        (13.911, 1.6, (1.6968, 55.5)),
        (63.769, d22, None),
        (0.0, 0.8, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
