"""US8270090B2/example-2: zoom lens, 12 elements, 5.07 to 18 mm, f/3.52 to 5.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d18
    1: (5.07, 3.52, 40.395, 0.5, 11.7, 5.5, 1.51),
    2: (9.4, 4.62, None, 7.05, 5.15, 3.99, 3.03),
    3: (18.0, 5.17, None, 11.7, 0.5, 2.05, 4.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.00709e-05, -2.05451e-06, 5.32718e-08, -1.05841e-09),
    6: (0.0, -1.04156e-04, -1.34664e-06, 0.0, 0.0),
    7: (0.0, -3.78501e-05, -1.99585e-06, 5.28166e-08, -9.43976e-10),
    13: (0.0, -1.004e-04, -2.48065e-05, 5.44127e-06, -1.24851e-07),
    14: (0.0, 2.01933e-04, -2.70624e-05, 7.50465e-06, -2.28331e-07),
    16: (0.0, -5.08693e-04, -2.87324e-05, 4.03028e-06, -2.26882e-07),
}  # fmt: skip


def rows(d7, d12, d15, d18):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.416, 0.8, (2.00069, 25.46)),  # 1
        (9.417, 2.15, None),
        (0.0, 8.2, (2.00069, 25.46)),
        (0.0, 0.3, None),
        (16.426, 2.83, (1.76802, 49.24)),  # 5
        (-19.89, 0.5, (1.84666, 23.78)),
        (-20.766, d7, None),
        (132.028, 0.5, (1.883, 40.76)),
        (7.73, 1.1, None),
        (-18.656, 0.45, (1.883, 40.76)),  # 10
        (9.229, 1.03, (1.92286, 20.88)),
        (18612.351, d12, None),
        (7.419, 1.55, (1.59201, 67.02)),
        (-382.725, 1.0, None),
        (0.0, d15, None),  # 15: stop
        (7.573, 2.29, (1.62299, 58.12)),
        (-8.645, 0.54, (1.92286, 20.88)),
        (-13.989, d18, None),
        (-19.406, 0.5, (2.0033, 28.27)),
        (4.287, 2.4, (1.497, 81.54)),  # 20
        (14.998, 0.9, None),
        (17.389, 1.81, (1.84666, 23.78)),
        (-263.974, 3.46, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.37, None),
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
