"""US11231566B2/example-5: zoom lens, 12 elements, 24.72 to 67.9 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d19, d23, d25
    1: (24.72, 4.0, 43.3, 2.0, 23.685, 8.059, 18.482, 0.101),
    2: (46.31, 4.0, None, 23.094, 7.628, 3.733, 34.186, 0.101),
    3: (67.9, 4.0, None, 37.212, 1.0, 1.0, 46.595, 0.102),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 1.27904e-05, 4.25474e-08, -1.06207e-10, 3.28727e-13),
    11: (0.0, -2.37429e-05, -4.66597e-09, -4.37585e-10, 2.03678e-12),
    18: (0.0, -1.38634e-05, 3.10542e-08, -4.01477e-11, 9.0145e-14),
    22: (0.0, -4.0448e-06, -1.42432e-08, 1.81173e-10, -7.62702e-13),
}  # fmt: skip


def rows(d3, d9, d19, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (119.326, 2.15, (1.84666, 23.8)),  # 1
        (68.71728, 8.6, (1.755, 52.3)),
        (-1041.5639, d3, None),
        (-457.171, 2.0, (1.85135, 40.1)),
        (20.61283, 7.414, None),  # 5
        (-71.55363, 1.5, (1.49782, 82.6)),
        (108.27671, 0.1, None),
        (42.73022, 4.055, (2.00069, 25.5)),
        (567.23839, d9, None),
        (0.0, 1.5, None),  # 10: stop
        (49.74902, 2.954, (1.55332, 71.7)),
        (-831.6807, 5.492, None),
        (119.77899, 3.0, (1.86074, 23.1)),
        (-32.91562, 0.1, None),
        (788.35305, 4.307, (1.49782, 82.6)),  # 15
        (-22.05418, 1.5, (1.86074, 23.1)),
        (30.0, 3.522, None),
        (41.01853, 7.0, (1.59201, 67)),
        (-22.23377, d19, None),
        (1063.6453, 2.804, (1.902, 25.3)),  # 20
        (-64.43734, 3.021, None),
        (-73.11499, 1.5, (1.80139, 45.5)),
        (30.5344, d23, None),
        (0.0, 1.5, (1.5168, 64.1)),
        (0.0, d25, None),  # 25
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
    # From surface 23, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
