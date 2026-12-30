"""Zoom lens, 5 elements, 4.789 to 13.117 mm, f/4.84 to 6.95. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d2, d6, d11
    1: (0.989872, 5.679, 0.3, 0.163),
    2: (1.41553, 1.813, 0.729, 3.576),
    3: (1.8868, 0.3, 1.51, 4.305),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.00249491, -4.68477e-05, -8.19213e-05, -4.21206e-07, 0.0, 0.0),
    4: (0.0, -0.00789969, 0.000353362, -0.000192721, 2.11383e-05, 0.0, 0.0),
    5: (0.0, -0.0100241, -0.000925022, -0.000163782, -3.57058e-05, 0.0, 0.0),
    6: (0.0, 0.00078003, -0.00114129, -0.000110596, 2.09199e-05, 0.0, 0.0),
    8: (0.0, -0.0180962, -0.00177796, 0.00463273, -0.00172488, 0.0, 0.0),
    9: (0.0, -0.0153208, 0.00437149, -9.49467e-05, -8.66214e-05, 0.0, 0.0),
    10: (0.0, -0.00206397, -0.000383473, 6.96913e-05, -1.60985e-06, -1.4275e-07, -3.70481e-09),
    11: (0.0, -0.00236291, 1.1406e-05, -6.17666e-05, 1.10643e-05, -4.70765e-07, -5.73691e-09),
}  # fmt: skip


def rows(d2, d6, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (20.8677, 0.8, 1.80076),  # 1
        (3.4718, d2, None),
        (3.3928, 1.1261, 1.53048),
        (5.4212, 1.3959, None),
        (2.5214, 1.7298, 1.53048),  # 5
        (-7.2378, d6, None),
        (0.0, 0.4293, None),
        (-13.2758, 1.3837, 1.7985),
        (3.12, 2.9872, None),
        (7.467, 1.9582, 1.55389),  # 10
        (-16.9629, d11, None),
        (0.0, 0.3, 1.5168),
        (0.0, 0.5, None),  # 13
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
lens = build(table, epd=epd, angle=39.11)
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
