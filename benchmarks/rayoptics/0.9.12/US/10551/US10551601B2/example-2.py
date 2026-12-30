"""Zoom lens, 9 elements, 1 to 2.94 mm, f/3.03 to 6.03. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d14, d16, d18
    1: (0.330033, 1.90212, 0.41369, 0.38614, 0.8612),
    2: (0.383459, 0.98604, 0.35509, 0.44474, 1.45446),
    3: (0.487562, 0.16214, 0.19202, 0.60782, 3.10802),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4124, 0.01484, 0.0293833, 0.0, 0.0),
    8: (-0.408, -0.0148182, 0.0, 0.122878, 0.0362602),
    9: (0.0, 0.0986346, 0.0, 0.0, 0.0),
    17: (0.0, -0.0185798, 0.00687964, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (2.2883, 0.092, 1.8061),  # 1
        (0.7373, 0.6564, None),
        (-9.1361, 0.0675, 1.72916),
        (3.9033, 0.0123, None),
        (1.7362, 0.2331, 1.80809),  # 5
        (6.0369, d6, None),
        (0.0, 0.0307, None),
        (0.8589, 0.2822, 1.58913),
        (-7.278, 0.0491, None),
        (1.6834, 0.2331, 1.58267),  # 10
        (-1.8084, 0.0675, 1.801),
        (0.7855, 0.0859, None),
        (2.57, 0.2025, 1.48749),
        (-1.2299, d14, None),
        (-7.9755, 0.0736, 1.673),  # 15
        (5.2416, d16, None),
        (2.8221, 0.1411, 1.58913),
        (6.9412, d18, None),
        (0.0, 0.0429, 1.5168),
        (0.0, 0.092, None),  # 20
        (0.0, 0.0429, 1.5168),
        (0.0, 0.0307, None),  # 22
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
lens = build(table, epd=epd, angle=43.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
