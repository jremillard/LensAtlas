"""US9964743B2/embodiment-1: zoom lens, 13 elements, 4 to 10.44 mm, f/1.6 to 2.2. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d14, d21, d24
    1: (4.0, 1.6, 36.87, 0.58, 39.42, 10.64, 7.61),
    2: (41.23, 2.8, 4.16, 25.47, 7.44, 7.79, 17.55),
    3: (152.0, 4.9, 1.13, 31.69, 1.8, 22.56, 2.2),
    4: (10.44, 2.2, 16.03, 13.02, 20.3, 12.47, 12.45),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.267885, -2.56132e-05, -5.61175e-08, -7.34706e-10),
    17: (-2.0, 2.7608e-05, -8.85679e-08, 0.0),
    22: (-2.03476, 2.60795e-05, -8.48223e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (63.482, 1.25, (1.85478, 24.8)),  # 1
        (38.084, 4.58, (1.497, 81.5)),
        (273.739, 0.15, None),
        (40.53, 3.41, (1.59522, 67.7)),
        (164.674, 0.1, None),  # 5
        (34.366, 2.49, (1.59522, 67.7)),
        (72.388, d7, None),
        (85.399, 0.45, (2.001, 29.1)),
        (7.562, 4.01, None),
        (-30.399, 0.4, (1.91082, 35.3)),  # 10
        (24.397, 0.12, None),
        (14.948, 3.33, (1.95906, 17.5)),
        (-20.844, 0.4, (2.001, 29.1)),
        (96.24, d14, None),
        (0.0, 0.34, None),  # 15: stop
        (12.978, 2.83, (1.58313, 59.4)),
        (168.207, 0.5, None),
        (17.489, 1.55, (1.72916, 54.7)),
        (60.02, 1.74, None),
        (20.062, 0.55, (1.85478, 24.8)),  # 20
        (9.095, d21, None),
        (15.613, 2.8, (1.55332, 71.7)),
        (-13.944, 0.5, (1.85478, 24.8)),
        (-21.413, d24, None),
        (0.0, 1.44, (1.515, 70)),  # 25
        (0.0, 3.8, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
