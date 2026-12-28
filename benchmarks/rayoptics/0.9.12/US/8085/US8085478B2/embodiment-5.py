"""US8085478B2/embodiment-5: zoom lens, 6 elements, 4.55 to 21.07 mm, f/2.88 to 7.78. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.55, 2.88, 36.88, 13.64, 4.91, 3.6),
    2: (13.23, 5.46, 16.32, 2.46, 14.48, 3.58),
    3: (21.07, 7.78, 10.42, 0.29, 23.08, 3.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-552.558, 1.17613e-04, 1.69941e-06, -6.1842e-08, 4.01512e-10, 0.0),
    2: (-1.68185, 1.17631e-03, -1.82191e-05, 9.43969e-07, -1.81545e-08, 0.0),
    5: (-1.08494, 1.06827e-03, 1.19765e-05, 7.99367e-07, -3.06143e-09, 1e-08),
    8: (12.3124, 4.58023e-09, 4.58023e-11, 4.58023e-13, 4.58023e-15, 0.0),
    9: (15.6985, 5.15497e-04, -4.33305e-05, 6.72224e-13, 6.72224e-15, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-51.347, 1.05, (1.84954, 40.1)),  # 1
        (6.285, 1.61, None),
        (9.383, 1.9, (2.2, 17)),
        (14.794, d4, None),
        (4.321, 1.7, (2, 40)),  # 5
        (26.092, 0.5, (1.80809, 22.8)),
        (3.296, 0.6, None),
        (13.224, 1.3, (1.7725, 49.6)),
        (-22.061, 0.5, None),
        (0.0, d10, None),  # 10: stop
        (17.492, 1.42, (1.6968, 55.5)),
        (-66.105, d12, None),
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
