"""US9946054B2/example-1: zoom lens, 15 elements, 3.91 to 239.59 mm, f/3.5 to 6.69. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d24, d27
    1: (3.91, 3.5, 39.07, 0.75, 33.13, 12.42, 2.1, 3.22, 9.0),
    2: (30.61, 5.7, 7.21, 42.64, 7.03, 5.29, 8.67, 13.51, 16.12),
    3: (239.59, 6.69, 0.93, 67.27, 0.63, 0.46, 14.85, 20.95, 7.47),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -1.05773e-04, -2.88334e-06, -3.31303e-08),
    16: (0.0, 3.98179e-05, -3.82062e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.694, 1.5, (1.91082, 35.3)),  # 1
        (51.88, 5.37, (1.497, 81.5)),
        (-352.628, 0.05, None),
        (47.383, 4.03, (1.497, 81.5)),
        (227.889, d5, None),  # 5
        (254.189, 0.7, (1.83481, 42.7)),
        (8.179, 3.9, None),
        (-69.344, 0.55, (1.804, 46.6)),
        (69.344, 1.35, None),
        (-26.448, 0.55, (1.83481, 42.7)),  # 10
        (124.436, 0.05, None),
        (24.466, 1.71, (1.95906, 17.5)),
        (-190.981, d13, None),
        (0.0, d14, None),  # 14: stop
        (9.65, 2.85, (1.55332, 71.7)),  # 15
        (-59.993, 1.69, None),
        (28.17, 0.5, (1.7725, 49.6)),
        (9.203, 0.52, None),
        (12.064, 0.5, (1.80518, 25.4)),
        (8.364, 3.79, (1.497, 81.5)),  # 20
        (-22.277, d21, None),
        (-139.087, 0.35, (1.7725, 49.6)),
        (8.37, 1.36, (1.68893, 31.1)),
        (26.638, d24, None),
        (20.41, 2.76, (1.65844, 50.9)),  # 25
        (-19.71, 0.46, (1.95906, 17.5)),
        (-36.854, d27, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 1.4, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
