"""Zoom lens, 11 elements, 1 to 2.61 mm, f/1.88 to 2.88. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d15, d17, d19
    1: (0.531915, 2.9146, 0.14493, 0.8139, 0.74153),
    2: (0.669492, 1.45214, 1.1602, 0.85831, 0.58058),
    3: (0.90625, 0.47826, 2.80044, 0.81112, 0.21655),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0126979, -0.00133695, 5.16445e-05),
    4: (0.0, -0.00336717, -0.00125425, -0.00181979),
    8: (0.0, -0.0152678, 0.000722094, -0.000402217),
    9: (0.0, 0.0201074, 0.0, 0.0),
    17: (0.0, 0.0234398, 0.000467999, 0.000754536),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (8.64261, 0.21739, 1.6968),  # 1
        (1.44928, 1.05797, None),
        (-5.58998, 0.11594, 1.59201),
        (4.19179, 0.30379, None),
        (4.84283, 0.30436, 1.84666),  # 5
        (-67.97868, d6, None),
        (0.0, 0.07246, None),
        (1.86965, 0.44802, 1.72903),
        (-7.50935, 0.02898, None),
        (3.22848, 0.23509, 1.497),  # 10
        (9.75758, 0.08695, 1.64769),
        (1.73854, 0.38272, None),
        (23.07107, 0.08696, 1.7495),
        (1.45638, 0.55736, 1.497),
        (-2.1748, d15, None),  # 15
        (-167.23232, 0.11594, 1.713),
        (17.28659, d17, None),
        (13.39219, 0.51738, 1.72916),
        (-2.7674, d19, None),
        (-2.7685, 0.11594, 1.48749),  # 20
        (-20.23344, 0.02899, None),
        (0.0, 0.06812, 1.5168),
        (0.0, 0.02174, None),
        (0.0, 0.10145, 1.5168),
        (0.0, 0.2174, None),  # 25
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
lens = build(table, epd=epd, angle=51.5)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
