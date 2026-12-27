"""US8576493B2/embodiment-4: zoom lens, 6 elements, 17.299 to 32.281 mm, f/4.19 to 5.7. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d4, d12
    1: (17.2994, 4.19061, 35.0103, 7.6167, 32.2539, 28.386509),
    2: (23.6313, 4.97062, None, 8.006, 17.5438, 33.350568),
    3: (32.2811, 5.69657, None, 8.3638, 6.5072, 40.098091),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.12574e-06, -1.70307e-07, 3.24878e-09, -2.05644e-11),
    4: (0.0, -1.57042e-05, -1.43458e-07, 2.4373e-09, -1.74973e-11),
    9: (0.0, -2.41672e-04, -3.68593e-06, 2.256e-07, -4.72564e-09),
    12: (0.0, -1.00644e-05, -1.00172e-06, 1.04753e-07, -1.63555e-09),
}  # fmt: skip


def rows(d2, d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (350.0, 1.2, (1.7725, 49.6)),  # 1
        (16.188, d2, None),
        (50.9363, 2.1, (1.63193, 23.4)),
        (864.3776, d4, None),
        (0.0, 1.2, None),  # 5: stop
        (14.4588, 0.8, (1.834, 37.3)),
        (8.2105, 3.2419, (1.72916, 54.7)),
        (116.8469, 7.5937, None),
        (-11.9089, 1.3254, (1.5436, 56)),
        (-8.7806, 0.4728, None),  # 10
        (-21.5152, 1.0, (1.63193, 23.4)),
        (-71.7714, d12, None),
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
