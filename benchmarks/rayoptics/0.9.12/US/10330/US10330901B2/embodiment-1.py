"""US10330901B2/embodiment-1: zoom lens, 12 elements, 5.74 to 33.8 mm, f/1.65 to 4.12. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18, d23
    1: (5.74, 1.65, 58.8, 40.65, 2.84, 1.92, 9.03),
    2: (11.63, 2.56, 27.1, 25.54, 7.42, 17.81, 3.67),
    3: (33.8, 4.12, 9.16, 2.88, 37.87, 9.99, 3.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.971302, 6.17761e-06, -1.42168e-08, 6.3821e-10, 1.67515e-12),
    9: (0.0, 2.36818e-05, -5.38427e-08, 9.11041e-10, 0.0),
    15: (0.0, -2.02138e-04, 2.98417e-06, -5.11932e-08, 0.0),
    16: (194.576, -1.42104e-04, 3.03111e-06, -5.45697e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d18, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.434, 1.2, (1.883, 40.8)),  # 1
        (13.542, 9.27, None),
        (-44.698, 1.0, (1.60311, 60.6)),
        (42.109, 0.12, None),
        (30.338, 2.0, (1.99692, 16.4)),  # 5
        (66.274, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (19.744, 3.9, (1.88202, 37.2)),
        (-75.673, 1.0, None),
        (28.119, 2.01, (1.497, 81.5)),  # 10
        (-87.275, 0.5, (1.84666, 23.9)),
        (16.22, 3.11, None),
        (70.265, 2.57, (1.497, 81.5)),
        (-19.671, d14, None),
        (-18.207, 0.5, (1.58313, 59.4)),  # 15
        (99.092, 2.11, None),
        (-11.602, 2.09, (1.804, 46.6)),
        (-10.168, d18, None),
        (20.457, 3.26, (1.6968, 55.5)),
        (-85.827, 0.11, None),  # 20
        (79.112, 2.44, (1.7725, 49.6)),
        (-32.714, 0.55, (1.85478, 24.8)),
        (57.786, d23, None),
        (0.0, 1.75, (1.51633, 64.1)),
        (0.0, 0.4, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
