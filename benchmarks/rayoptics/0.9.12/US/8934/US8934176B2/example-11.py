"""US8934176B2/example-11: zoom lens, 10 elements, 6.9 to 12.61 mm, f/3.62 to 5.77. RayOptics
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
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d19
    1: (6.9, 3.62, 49.415, 11.9986, 14.666247),
    2: (9.5, 4.52, 39.805, 5.7487, 19.257633),
    3: (12.61, 5.77, 31.985, 1.6581, 24.749446),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (10.2695, 6.5208e-08, 4.5111e-09, 0.0),
    2: (-1.6591, 0.0, 0.0, 0.0),
    4: (1.738, 1.5432e-04, 3.8186e-07, 0.0),
    19: (-22.6774, -1.3542e-04, 5.0739e-06, -6.228e-08),
}  # fmt: skip


def rows(d6, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.6582, 1.8, (1.76802, 49.23)),  # 1
        (11.1606, 10.6, None),
        (-41.8065, 3.2, (1.76802, 49.23)),
        (17.5136, 3.8, None),
        (14.4408, 2.3, (1.92286, 20.88)),  # 5
        (23.094, d6, None),
        (13.219, 1.5, (1.755, 52.32)),
        (37.929, 1.6, None),
        (0.0, 1.5, None),  # 9: stop
        (21.6826, 6.5, (1.49782, 82.56)),  # 10
        (-9.3713, 1.0, (1.883, 40.77)),
        (-50.0183, 1.42, None),
        (11.9486, 1.2, (1.90366, 31.31)),
        (7.9899, 2.5, (1.49782, 82.56)),
        (-409.7597, 1.25, None),  # 15
        (-5817.7134, 1.8, (1.49782, 82.56)),
        (-17.31, 0.4, None),
        (-13.7854, 1.2, (1.76802, 49.23)),
        (-21.3255, d19, None),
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
