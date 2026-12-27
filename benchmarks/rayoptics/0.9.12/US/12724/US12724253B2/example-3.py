"""US12724253B2/example-3: zoom lens, 10 elements, 3.64 to 17.85 mm, f/1.96 to 5.05. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18
    1: (3.64, 1.96, 56.24, 20.17, 0.81, 0.92),
    2: (10.16, 3.41, None, 4.99, 2.38, 8.98),
    3: (17.85, 5.05, None, 0.89, 5.54, 15.45),
}

ASPHERES = {  # surface: K, A4
    8: (-1.73438, -9.56202e-06),
    9: (-1.01922, 8.83438e-05),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.824, 0.66, (1.804, 46.5)),  # 1
        (9.455, 4.24, None),
        (-16.906, 0.6, (1.6993, 51.1)),
        (12.794, 0.26, None),
        (15.208, 1.89, (1.95906, 17.5)),  # 5
        (83.82, d6, None),
        (0.0, 0.18, None),  # 7: stop
        (10.864, 2.35, (1.59201, 67)),
        (-26.966, 1.88, None),
        (14.568, 1.98, (1.95375, 32.3)),  # 10
        (-15.399, 0.87, (1.85478, 24.8)),
        (7.401, 3.3, None),
        (11.993, 2.1, (1.497, 81.5)),
        (-12.195, d14, None),
        (-26.067, 1.12, (1.92286, 18.9)),  # 15
        (-13.596, 0.99, None),
        (-9.228, 0.6, (2.001, 29.1)),
        (-25.318, d18, None),
        (12.116, 0.86, (1.8515, 40.8)),
        (17.551, 2.61, None),  # 20
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
