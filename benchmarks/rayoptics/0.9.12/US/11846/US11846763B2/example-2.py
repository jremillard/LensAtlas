"""US11846763B2/example-2: zoom lens, 24 elements, 30.5 to 585 mm, f/4 to 8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d17, d23, d26, d31, d34, d42
    1: (30.5, 4.0, 35.35, 1.2, 97.23, 5.76, 20.41, 2.22, 20.54, 33.01),
    2: (302.0, 6.76, 4.1, 126.39, 17.29, 19.65, 6.52, 4.14, 36.39, 92.26),
    3: (585.0, 8.0, 2.12, 144.72, 2.0, 24.16, 2.0, 2.36, 85.1, 100.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, -5.87534e-07, -3.33478e-10, -1.17968e-12),
}  # fmt: skip


def rows(d6, d17, d23, d26, d31, d34, d42):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.8, None),  # 1
        (188.901, 4.0, (1.8061, 33.3)),
        (120.086, 11.4, (1.497, 81.5)),
        (1867.591, 0.2, None),
        (134.277, 8.04, (1.497, 81.5)),  # 5
        (825.9, d6, None),
        (294.228, 2.4, (1.883, 40.8)),
        (30.173, 12.0, None),
        (-76.54, 2.0, (1.883, 40.8)),
        (176.969, 0.2, None),  # 10
        (114.152, 8.0, (1.84666, 23.8)),
        (-61.516, 0.2, None),
        (-77.693, 2.0, (1.8919, 37.1)),
        (158.995, 0.2, None),
        (77.336, 6.01, (1.6727, 32.1)),  # 15
        (-166.138, 2.0, (1.8919, 37.1)),
        (-357.013, d17, None),
        (0.0, 1.5, None),  # 18: stop
        (42.383, 4.79, (1.85478, 24.8)),
        (5689.634, 0.2, None),  # 20
        (35.365, 5.68, (1.497, 81.5)),
        (-218.398, 1.45, (1.84666, 23.8)),
        (30.749, d23, None),
        (-91.776, 2.81, (1.65844, 50.9)),
        (-40.443, 1.3, (1.59522, 67.7)),  # 25
        (349.809, d26, None),
        (118.743, 3.98, (1.691, 54.8)),
        (-75.539, 0.2, None),
        (58.391, 6.32, (1.59522, 67.7)),
        (-40.419, 1.5, (1.90366, 31.3)),  # 30
        (-151.366, d31, None),
        (-109.232, 5.2, (1.90366, 31.3)),
        (-24.664, 1.3, (1.8515, 40.8)),
        (87.557, d34, None),
        (119.777, 1.6, (1.84666, 23.8)),  # 35
        (74.154, 5.7, (1.53172, 48.8)),
        (-143.703, 0.2, None),
        (452.277, 3.5, (1.51823, 58.9)),
        (-91.835, 10.96, None),
        (-73.186, 1.6, (1.8515, 40.8)),  # 40
        (45.093, 6.28, (1.74077, 27.8)),
        (-352.595, d42, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.13, None),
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
    # From surface 42, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[41:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
