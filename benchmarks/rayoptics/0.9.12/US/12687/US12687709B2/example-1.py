"""Camera lens, 16 elements, 102.86 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 35.5917

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    27: (0.0, 9.61768e-06, 1.56877e-08, -4.92862e-11, 1.29299e-13, -7.4654e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1598.6404, 3.33, 1.83481),  # 1
    (-179.4707, 0.2, None),
    (80.9451, 1.2, 1.85451),
    (38.973, 7.07, 1.59319),
    (865.5813, 0.2, None),  # 5
    (47.0836, 4.57, 1.59319),
    (210.081, 3.662, None),
    (-242.9579, 1.1, 1.5186),
    (48.3271, 1.613, None),
    (122.3852, 1.1, 1.72047),  # 10
    (28.609, 2.66, 1.94595),
    (44.8866, 25.484, None),
    (0.0, 24.986, None),
    (85.768, 2.4, 1.83481),
    (-644.4854, 0.2, None),  # 15
    (79.2129, 1.1, 1.85451),
    (32.895, 5.48, 1.59319),
    (-109.8711, 2.206, None),
    (163.4895, 1.1, 1.95375),
    (45.674, 1.84, None),  # 20
    (85.0464, 1.1, 1.5186),
    (23.897, 3.21, 1.94595),
    (29.2234, 2.983, None),
    (34.9435, 1.5, 2.00069),
    (21.6656, 8.8, 1.8044),  # 25
    (250.8917, 21.97, None),
    (-26.4605, 1.53, 1.5168),
    (-47.3182, 16.782085, None),  # 28
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=12.03)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
