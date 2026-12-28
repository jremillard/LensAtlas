"""US11846763B2/example-3: zoom lens, 26 elements, 30.5 to 585 mm, f/4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d6, d17, d23, d26, d31, d34, d39, d42, d45
    1: (30.5, 4.0, 35.35, 1.2, 95.86, 5.92, 22.44, 2.25, 18.66, 7.65, 2.14, 34.26),
    2: (302.0, 6.76, 4.1, 124.37, 9.66, 19.85, 8.51, 3.6, 27.29, 32.31, 5.39, 72.43),
    3: (585.0, 8.0, 2.12, 145.66, 3.11, 26.23, 2.13, 2.25, 63.88, 22.77, 6.53, 94.33),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, -9.09245e-08, 1.13476e-10, -6.46254e-13),
}  # fmt: skip


def rows(d6, d17, d23, d26, d31, d34, d39, d42, d45):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.8, None),  # 1
        (223.463, 4.0, (1.8061, 33.3)),
        (133.187, 11.47, (1.497, 81.5)),
        (-1959.031, 0.2, None),
        (126.71, 8.05, (1.497, 81.5)),  # 5
        (530.754, d6, None),
        (189.567, 2.4, (1.883, 40.8)),
        (28.256, 11.35, None),
        (-124.138, 2.0, (1.883, 40.8)),
        (122.879, 0.2, None),  # 10
        (64.284, 8.71, (1.84666, 23.8)),
        (-74.483, 0.2, None),
        (-79.39, 2.0, (1.8919, 37.1)),
        (98.962, 0.2, None),
        (70.205, 6.01, (1.6727, 32.1)),  # 15
        (-150.639, 2.0, (1.8919, 37.1)),
        (902.37, d17, None),
        (0.0, 1.5, None),  # 18: stop
        (52.534, 4.42, (1.85478, 24.8)),
        (-373.094, 0.2, None),  # 20
        (34.325, 6.56, (1.497, 81.5)),
        (-183.232, 1.82, (1.84666, 23.8)),
        (34.368, d23, None),
        (-93.156, 2.84, (1.65844, 50.9)),
        (-40.085, 1.3, (1.59522, 67.7)),  # 25
        (297.349, d26, None),
        (216.877, 3.68, (1.691, 54.8)),
        (-67.658, 0.2, None),
        (47.104, 6.62, (1.59522, 67.7)),
        (-42.486, 1.5, (1.90366, 31.3)),  # 30
        (-153.552, d31, None),
        (-106.102, 5.07, (1.90366, 31.3)),
        (-24.067, 1.3, (1.8515, 40.8)),
        (73.203, d34, None),
        (327.023, 1.6, (1.84666, 23.8)),  # 35
        (150.439, 3.57, (1.53172, 48.8)),
        (-119.144, 0.2, None),
        (148.328, 3.5, (1.51823, 58.9)),
        (-169.036, d39, None),
        (-145.716, 1.6, (1.834, 37.3)),  # 40
        (41.303, 3.91, (1.74077, 27.8)),
        (119.417, d42, None),
        (136.097, 1.6, (1.90366, 31.3)),
        (49.86, 4.96, (1.74077, 27.8)),
        (-838.454, d45, None),  # 45
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.12, None),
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
    # From surface 45, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[44:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
