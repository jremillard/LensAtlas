"""US12809138B2/example-11: zoom lens, 11 elements, 14.44 to 29.09 mm, f/4.1 to 6.4. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d9, d18, d20
    1: (14.44, 4.1, 43.41, 16.17, 2.41, 6.75),
    2: (20.17, 5.07, None, 8.48, 3.08, 13.76),
    3: (29.09, 6.4, None, 0.8, 8.46, 16.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.92346e-04, 1.46585e-06, -5.19278e-09),
    4: (0.0, -2.49552e-04, 1.56459e-06, -7.02285e-09),
    19: (0.0, 2.25885e-04, -7.11818e-07, -1.70513e-08),
    20: (0.0, 2.8361e-04, -1.54983e-06, -2.79368e-09),
}  # fmt: skip


def rows(d9, d18, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (620.156, 1.0, (1.8061, 40.9)),  # 1
        (13.951, 3.2, None),
        (31.386, 1.77, (1.5311, 55.9)),
        (16.34, 2.55, None),
        (-2188.375, 1.0, (1.43875, 94.7)),  # 5
        (22.775, 3.74, (1.90043, 37.4)),
        (-107.41, 1.34, None),
        (-53.431, 1.0, (1.43875, 94.7)),
        (-351.116, d9, None),
        (18.205, 2.17, (1.6968, 55.5)),  # 10
        (-182.56, 2.82, None),
        (0.0, 0.8, None),  # 12: stop
        (11.712, 2.38, (1.43875, 94.7)),
        (-80.486, 0.31, None),
        (-25.729, 2.0, (1.60342, 38)),  # 15
        (10.136, 1.04, None),
        (20.451, 2.17, (1.43875, 94.7)),
        (-17.817, d18, None),
        (-40.343, 1.5, (1.5311, 55.9)),
        (106.642, d20, None),  # 20
        (-547.596, 5.61, (1.497, 81.5)),
        (-21.883, 13.1, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
