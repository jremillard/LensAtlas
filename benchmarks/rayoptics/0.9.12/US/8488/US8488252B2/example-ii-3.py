"""Zoom lens, 8 elements, 5.1471 to 24.2442 mm, f/3.37951 to 5.82717. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # entrance pupil diameter, d3, d7, d13, d15, d17
    1: (1.52303, 0.5, 13.2159, 2.067, 5.5634, 0.507756),
    2: (2.6214, 6.3404, 5.0825, 6.0369, 5.7503, 0.479769),
    3: (4.16054, 13.0419, 1.45, 13.9177, 2.5306, 0.486992),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.55793e-05, 9.89542e-08, -2.52133e-09, 1.88413e-11),
    4: (0.0, 0.000221228, -2.60266e-06, 2.80404e-08, -2.18179e-10),
    5: (-4.02825, 0.00244947, -6.10416e-05, 1.81237e-06, -2.33467e-08),
    9: (-0.327967, -0.000238864, 2.0534e-06, -2.80359e-07, 2.49143e-07),
    14: (0.0, -0.00021884, 2.64753e-05, -1.4306e-06, 2.94071e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (45.85976, 0.8, 1.99537),  # 1
        (29.11404, 2.9, 1.72916),
        (-53.85413, d3, None),
        (-25.46575, 0.9, 1.85976),
        (5.6344, 1.2653, None),  # 5
        (7.75478, 1.7, 1.94595),
        (16.03039, d7, None),
        (0.0, 0.0, None),
        (4.71706, 2.5, 1.85976),
        (-18.88062, 0.4, 1.84666),  # 10
        (4.07067, 0.6, None),
        (27.20686, 1.7, 1.883),
        (-13.21394, d13, None),
        (-27.27719, 1.8, 1.58913),
        (-9.08645, d15, None),  # 15
        (0.0, 1.0, 1.5168),
        (0.0, d17, None),  # 17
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=39.6206)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
