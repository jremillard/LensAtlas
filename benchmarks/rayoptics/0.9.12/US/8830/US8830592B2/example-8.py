"""Zoom lens, 14 elements, 16.48 to 29.1 mm, f/4.41 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d10, d24
    1: (3.73696, 22.8388, 38.293211),
    2: (4.53686, 7.47127, 51.012009),
    3: (4.94898, 1.56898, 59.637766),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (11.7326, 2.83606e-07, 4.94742e-10, 4.56144e-13, -3.11089e-16, 1.4795e-20),
    2: (-1.0904, -6.75619e-06, -1.80695e-08, -4.6795e-12, -4.79969e-14, 2.142e-16),
    5: (-1.0, 2.50236e-05, 2.14959e-08, 1.65356e-10, -1.19372e-13, -1.7563e-15),
}  # fmt: skip


def rows(d10, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (118.9748, 3.0, 1.74443),  # 1
        (14.7456, 11.0, None),
        (284.322, 3.0, 1.5168),
        (70.0, 1.0, 1.55389),
        (-763.4452, 4.5, None),  # 5
        (-55.5066, 2.0, 1.816),
        (17.0766, 7.0, 1.60342),
        (75.0652, 0.1, None),
        (32.6574, 5.0, 1.71736),
        (-157.9244, d10, None),  # 10
        (23.8427, 1.0, 1.795),
        (15.6582, 3.0, 1.49782),
        (-1090.622, 6.0, None),
        (0.0, 0.7, None),
        (26.3772, 2.5, 1.49782),  # 15
        (-77.6232, 4.6, None),
        (-39.5697, 8.0, 1.744),
        (-168.4305, 2.0, None),
        (-92.1532, 1.0, 1.755),
        (20.6673, 5.0, 1.51823),  # 20
        (-21.0064, 0.1, None),
        (-353.1908, 5.5, 1.49782),
        (-13.5255, 1.0, 1.83481),
        (-31.7192, d24, None),  # 24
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
lens = build(table, epd=epd, angle=53.17)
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
