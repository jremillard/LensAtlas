"""US10310240B2/data-6: zoom lens, 11 elements, 3.95 to 27.38 mm, f/1.65 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d2, d10, d16, d18, d20
    1: (3.95, 1.65, 58.2, 0.6, 40.61, 1.5, 3.14, 1.0),
    2: (14.75, 2.59, 16.4, 24.37, 8.25, 5.26, 1.98, 6.98),
    3: (27.38, 4.0, 8.98, 22.48, 0.84, 8.17, 4.43, 10.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0410535, -6.81622e-05, -7.56211e-07, 1.57624e-08, -1.43358e-10),
    12: (0.0, 1.19898e-04, -1.07739e-06, 2.20808e-08, -1.7364e-10),
    16: (1.58083, 1.14026e-04, 5.30962e-07, -1.70318e-08, 2.45225e-10),
}  # fmt: skip


def rows(d2, d10, d16, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.79, 5.01, (1.60311, 60.6)),  # 1
        (88.205, d2, None),
        (45.509, 1.2, (1.8515, 40.8)),
        (10.521, 6.56, None),
        (65.472, 0.9, (1.7725, 49.6)),  # 5
        (18.69, 4.74, None),
        (-18.602, 0.8, (1.59522, 67.7)),
        (-137.681, 0.15, None),
        (42.159, 1.92, (1.92286, 18.9)),
        (-242.367, d10, None),  # 10
        (11.959, 4.3, (1.55332, 71.7)),
        (-28.531, 2.03, None),
        (0.0, 1.39, None),  # 13: stop
        (14.433, 0.5, (2.00069, 25.5)),
        (7.766, 4.46, (1.4971, 81.6)),  # 15
        (-16.473, d16, None),
        (240.359, 0.5, (1.497, 81.5)),
        (6.452, d18, None),
        (-30.0, 0.5, (1.497, 81.5)),
        (50.0, d20, None),  # 20
        (17.09, 2.71, (1.59522, 67.7)),
        (-18.58, 3.04, None),
        (0.0, 1.99, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
