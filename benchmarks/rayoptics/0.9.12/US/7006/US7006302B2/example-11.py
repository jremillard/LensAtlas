"""US7006302B2/example-11: zoom lens, 8 elements, 38.818 to 144.75 mm, f/6 to 13.24. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16
    1: (38.818, 6.0, 28.315, 5.13, 10.46, 8.0),
    2: (75.5, 9.0, 15.568, 13.02, 5.31, 23.86),
    3: (144.75, 13.24, 8.377, 18.78, 1.63, 51.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -5.6608e-05, -3.01173e-07, 6.30927e-08, 6.95563e-10),
    12: (0.0, 4.39188e-05, 8.28632e-07, -8.75173e-08, 3.51044e-09),
    13: (0.0, -1.46697e-05, -3.48678e-06, 3.4837e-08, -8.44257e-11),
    14: (0.0, -1.53898e-04, -3.13208e-06, 2.3072e-08, -1.23645e-10),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-21.913, 1.2, (1.84666, 23.78)),  # 1
        (-29.024, 0.2, None),
        (22.87, 3.49, (1.497, 81.54)),
        (-82.843, d4, None),
        (0.0, 1.16, None),  # 5: stop
        (-37.75, 1.1, (1.84666, 23.78)),
        (-205.201, 0.55, None),
        (44.797, 3.48, (1.61293, 37)),
        (-6.203, 1.1, (1.788, 47.37)),
        (35.802, 0.44, None),  # 10
        (26.158, 3.8, (1.58313, 59.38)),
        (-9.995, d12, None),
        (-76.181, 3.3, (1.52542, 55.78)),
        (-120.546, 2.5, None),
        (-11.0, 1.5, (1.7725, 49.6)),  # 15
        (5177.747, d16, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
