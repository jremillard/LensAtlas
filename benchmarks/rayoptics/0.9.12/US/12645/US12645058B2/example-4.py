"""US12645058B2/example-4: zoom lens, 11 elements, 51.47 to 210.87 mm, f/5.1 to 7.24. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d3, d6, d11, d15, d18, d20
    1: (51.47, 5.1, 14.86, 2.0, 20.6, 9.66, 16.75, 9.65, 15.54),
    2: (114.27, 6.43, 6.82, 38.81, 13.52, 3.63, 9.01, 31.86, 14.18),
    3: (210.87, 7.24, 3.71, 59.86, 4.06, 1.0, 2.11, 44.34, 20.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 2.95366e-05, 1.01448e-07, -4.38121e-09, 1.20732e-10, -1.07166e-12),
}  # fmt: skip


def rows(d3, d6, d11, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.458, 1.5, (1.91082, 35.2)),  # 1
        (35.037, 5.15, (1.497, 81.5)),
        (-366.33, d3, None),
        (-56.903, 0.8, (1.7725, 49.6)),
        (16.111, 2.23, (2.0509, 26.9)),  # 5
        (31.017, d6, None),
        (0.0, 0.38, None),  # 7: stop
        (23.604, 3.3, (1.48749, 70.2)),
        (-38.962, 3.39, None),
        (-19.447, 1.0, (1.84666, 23.9)),  # 10
        (-33.056, d11, None),
        (58.134, 3.39, (1.497, 81.5)),
        (-19.972, 1.08, None),
        (-24.146, 1.9, (1.5311, 55.9)),
        (-36.705, d15, None),  # 15
        (-173.201, 1.5, (1.89286, 20.4)),
        (-42.875, 0.7, (1.7725, 49.6)),
        (34.214, d18, None),
        (-20.708, 2.0, (1.67118, 59.7)),
        (-23.875, d20, None),  # 20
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
