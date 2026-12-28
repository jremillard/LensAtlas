"""US8213092B2/embodiment-4: zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.32 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16, d18
    1: (4.63, 2.32, 35.47, 33.58, 2.8, 3.0, 2.02),
    2: (15.94, 3.92, 13.66, 5.9, 7.75, 7.89, 4.69),
    3: (34.8, 7.0, 6.35, 0.91, 16.47, 14.35, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1478.77, 1.3681e-04, -1.41587e-06, 7.02723e-09, -2.77548e-11),
    2: (-1.10984, 3.86968e-04, -1.24593e-06, 3.82518e-08, 8.937e-10),
    6: (-0.0839199, -6.60935e-05, 2.3419e-06, 4.23575e-10, 1.40642e-09),
    7: (-11593.5, -2.29947e-05, 3.17467e-06, 8.2863e-08, -1.02169e-09),
}  # fmt: skip


def rows(d4, d13, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-162.863, 1.3, (1.8044, 39.6)),  # 1
        (7.102, 3.49, None),
        (13.662, 2.1, (1.92286, 18.9)),
        (27.056, d4, None),
        (0.0, -0.6, None),  # 5: stop
        (10.394, 2.5, (1.7725, 49.6)),
        (-372.713, 0.38, None),
        (8.427, 2.75, (1.6968, 55.5)),
        (-34.261, 0.85, (2.0033, 28.3)),
        (6.1, 1.3, None),  # 10
        (32.425, 1.4, (1.65844, 50.9)),
        (-14.259, 0.0, None),
        (0.0, d13, None),
        (-17.191, 0.6, (1.7725, 49.6)),
        (269.381, 0.2, None),  # 15
        (0.0, d16, None),
        (14.955, 2.0, (1.6968, 55.5)),
        (-41.512, d18, None),
        (0.0, 1.3, (1.51633, 64.1)),
        (0.0, 0.64, None),  # 20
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
