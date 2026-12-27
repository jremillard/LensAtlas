"""US9625686B2/example-3: zoom lens, 15 elements, 10.3 to 97 mm, f/3.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d27
    1: (10.3, 3.5, 39.855, 2.319, 19.087, 6.245, 14.013251),
    2: (50.0, 5.2, None, 39.217, 5.422, 3.394, 36.640973),
    3: (97.0, 5.6, None, 52.463, 2.4, 3.481, 44.300608),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.28e-05, 5.16e-08, -8.45e-10, 2.36e-11),
    23: (0.0, -5.71e-05, 2.7e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (167.891, 1.6, (1.95, 29.37)),  # 1
        (69.549, 5.925, (1.49782, 82.51)),
        (-183.905, 0.1, None),
        (56.184, 4.388, (1.729157, 54.66)),
        (198.836, d5, None),  # 5
        (41.829, 1.2, (1.882997, 40.76)),
        (8.946, 3.756, None),
        (-17.431, 1.2, (1.864742, 41.92)),
        (38.456, 0.1, None),
        (20.545, 3.705, (1.84666, 23.78)),  # 10
        (-15.937, 0.629, None),
        (-11.749, 1.2, (1.882997, 40.76)),
        (-35.044, d13, None),
        (24.738, 2.73, (1.754999, 52.31)),
        (-36.975, 0.5, None),  # 15
        (0.0, 1.6, None),  # 16: stop
        (14.497, 3.278, (1.49782, 82.51)),
        (-19.591, 1.2, (1.851149, 25.12)),
        (97.099, 2.184, None),
        (-105.628, 1.2, (1.875733, 41.21)),  # 20
        (8.299, 2.78, (1.93996, 33.32)),
        (26.001, d22, None),
        (20.461, 3.205, (1.49782, 82.51)),
        (-22.765, 0.1, None),
        (175.793, 3.93, (1.616359, 38.32)),  # 25
        (-9.172, 1.2, (1.883682, 40.65)),
        (-65.712, d27, None),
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
