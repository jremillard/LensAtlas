"""Zoom lens, 13 elements, 70 to 300 mm, f/4.2 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d5, d8, d13, d17, d20, d23
    1: (16.6667, 4.56, 41.56, 19.67, 1.0, 38.95, 23.56),
    2: (24.7748, 34.02, 24.34, 11.78, 4.23, 21.92, 62.47),
    3: (41.6667, 66.82, 5.16, 3.01, 7.82, 3.52, 105.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -6.21812e-05, -6.99576e-08, -9.13103e-11, -2.47166e-12, 1.49716e-14),
    17: (0.0, -4.63866e-05, -2.29469e-08, -7.19123e-11, -7.36741e-13, 5.69474e-15),
}  # fmt: skip


def rows(d5, d8, d13, d17, d20, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (72.901, 5.0, 1.48749),  # 1
        (-5116.308, 0.15, None),
        (96.485, 1.9, 1.8061),
        (38.718, 5.96, 1.5941),
        (151.108, d5, None),  # 5
        (-138.145, 1.0, 1.755),
        (25.532, 2.85, 2.0509),
        (44.316, d8, None),
        (0.0, 0.6, None),
        (40.918, 3.54, 1.5941),  # 10
        (-110.268, 5.49, None),
        (-40.305, 1.3, 2.00069),
        (-86.998, d13, None),
        (-32.977, 2.71, 1.5941),
        (-19.917, 0.36, None),  # 15
        (-28.313, 2.5, 1.6804),
        (-28.575, d17, None),
        (43.49, 1.0, 1.84666),
        (34.968, 2.47, 1.497),
        (73.461, d20, None),  # 20
        (1108.89, 3.1, 1.92119),
        (-60.469, 0.95, 1.83481),
        (47.468, d23, None),  # 23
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
lens = build(table, epd=epd, angle=17.17)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=8.23)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=4.12)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
