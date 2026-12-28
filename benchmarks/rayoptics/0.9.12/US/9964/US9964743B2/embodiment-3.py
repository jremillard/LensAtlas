"""US9964743B2/embodiment-3: zoom lens, 14 elements, 3.6 to 9.28 mm, f/1.8 to 2.5. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d23, d26
    1: (3.6, 1.8, 39.8, 0.6, 48.76, 12.13, 4.03),
    2: (40.18, 3.5, 4.27, 31.79, 10.04, 5.22, 18.47),
    3: (180.0, 5.6, 0.95, 39.59, 1.77, 22.13, 2.03),
    4: (9.28, 2.5, 17.92, 14.25, 27.13, 15.89, 8.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.267885, 3.1381e-06, -1.61502e-07, -1.78081e-09),
    17: (-1.97044, 4.3715e-05, -3.95984e-07, 0.0),
    24: (-2.24477, 3.33214e-05, -4.39373e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.615, 1.25, (1.85478, 24.8)),  # 1
        (43.505, 6.69, (1.497, 81.5)),
        (350.006, 0.15, None),
        (47.844, 3.39, (1.59522, 67.7)),
        (126.104, 0.1, None),  # 5
        (40.721, 3.08, (1.59522, 67.7)),
        (95.108, d7, None),
        (45.836, 0.45, (2.001, 29.1)),
        (7.2, 4.97, None),
        (-32.239, 0.4, (1.91082, 35.3)),  # 10
        (24.28, 0.12, None),
        (14.516, 3.66, (1.95906, 17.5)),
        (-21.812, 0.4, (2.001, 29.1)),
        (60.799, d14, None),
        (0.0, 0.34, None),  # 15: stop
        (12.896, 3.5, (1.58313, 59.4)),
        (62.566, 0.1, None),
        (19.668, 1.68, (1.72916, 54.7)),
        (46.477, 1.0, None),
        (17.142, 0.55, (1.84666, 23.8)),  # 20
        (9.45, 2.84, None),
        (20.277, 2.0, (1.48749, 70.2)),
        (195.097, d23, None),
        (18.649, 2.2, (1.55332, 71.7)),
        (-23.644, 0.5, (1.85478, 24.8)),  # 25
        (-53.634, d26, None),
        (0.0, 1.44, (1.515, 70)),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
