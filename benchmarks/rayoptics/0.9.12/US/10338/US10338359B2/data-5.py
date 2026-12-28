"""US10338359B2/data-5: zoom lens, 14 elements, 3.97 to 174.78 mm, f/1.65 to 4.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d23, d25
    1: (3.97, 1.65, 38.6, 0.6, 30.79, 6.39, 4.22, 1.98),
    2: (43.52, 3.0, 4.21, 25.19, 6.2, 1.18, 8.88, 2.53),
    3: (174.78, 4.9, 1.05, 30.59, 0.8, 0.6, 1.9, 10.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-1.10884, 5.19322e-05, -1.23956e-07, 1.2216e-09, -1.19281e-11),
    22: (0.404079, -5.157e-04, -7.28653e-06, 5.30036e-10, -5.65112e-09),
    23: (-0.786419, 2.38274e-05, -3.52404e-06, 9.78293e-10, -1.11232e-09),
}  # fmt: skip


def rows(d7, d15, d16, d23, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.851, 1.3, (1.85478, 24.8)),  # 1
        (37.27, 4.94, (1.497, 81.5)),
        (246.433, 0.15, None),
        (42.053, 3.43, (1.59522, 67.7)),
        (136.112, 0.1, None),  # 5
        (32.187, 3.51, (1.59522, 67.7)),
        (76.439, d7, None),
        (87.603, 0.6, (1.95375, 32.3)),
        (7.309, 2.93, None),
        (53.525, 0.5, (1.8515, 40.8)),  # 10
        (13.375, 2.14, None),
        (-20.387, 0.5, (1.7725, 49.6)),
        (53.565, 0.1, None),
        (20.354, 2.06, (1.95906, 17.5)),
        (-57.827, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (10.947, 3.82, (1.7645, 49.1)),
        (440.738, 3.86, None),
        (27.425, 0.45, (2.001, 29.1)),
        (6.521, 2.91, (1.437, 95.1)),  # 20
        (18.605, 1.01, None),
        (7.681, 3.66, (1.497, 81.5)),
        (-12.855, d23, None),
        (-56.321, 0.4, (1.95375, 32.3)),
        (7.732, d25, None),  # 25
        (18.313, 1.95, (1.84666, 23.9)),
        (-17.525, 2.28, None),
        (0.0, 2.0, (1.51633, 64.1)),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
