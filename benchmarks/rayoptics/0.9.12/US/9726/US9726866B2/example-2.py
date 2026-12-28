"""US9726866B2/example-2: zoom lens, 13 elements, 3.9 to 115.42 mm, f/1.85 to 3.3. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d22, d25, d27
    1: (3.9, 1.85, 35.23, 0.83, 38.98, 6.55, 12.11, 7.93, 0.993834),
    2: (42.44, 2.94, 3.71, 33.21, 6.6, 3.86, 7.59, 15.15, 0.991053),
    3: (115.42, 3.3, 1.37, 38.15, 1.66, 3.09, 16.35, 7.15, 0.988195),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-0.248235, -1.62827e-05, -1.20469e-07),
    21: (-5.8865, 3.74746e-05, -5.23611e-07),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (156.468, 1.65, (1.8061, 33.3)),  # 1
        (48.625, 5.92, (1.437, 95.1)),
        (-179.01, 0.17, None),
        (65.127, 2.83, (1.497, 81.5)),
        (432.018, 0.17, None),  # 5
        (35.27, 4.29, (1.59522, 67.7)),
        (139.631, d7, None),
        (220.919, 0.66, (1.883, 40.8)),
        (7.915, 3.1, None),
        (487.28, 0.6, (2.00069, 25.5)),  # 10
        (50.122, 1.3, None),
        (-21.009, 0.6, (1.91082, 35.3)),
        (42.671, 0.17, None),
        (23.455, 2.02, (2.10205, 16.8)),
        (-73.508, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (11.018, 3.24, (1.58313, 59.4)),
        (-217.714, 3.64, None),
        (-97.507, 0.6, (1.8061, 33.3)),
        (12.376, 0.52, None),  # 20
        (18.354, 2.21, (1.55332, 71.7)),
        (-29.919, d22, None),
        (15.788, 3.01, (1.59522, 67.7)),
        (-14.064, 0.6, (1.90366, 31.3)),
        (-29.892, d25, None),  # 25
        (0.0, 1.97, (1.51633, 64.1)),
        (0.0, d27, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
