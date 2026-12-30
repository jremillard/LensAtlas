"""Zoom lens, 10 elements, 6.5036 to 24.5219 mm, f/3.64295 to 6.11128. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d18, d24
    1: (1.78526, 0.5, 8.4203, 5.6166, 2.1535, 2.606993),
    2: (3.08169, 4.7555, 4.1648, 3.6687, 4.1014, 2.648001),
    3: (4.01256, 8.0966, 0.8236, 1.8461, 5.924, 2.65206),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.000165904, 4.25212e-06, -1.67809e-07, 2.80373e-09, 0.0),
    6: (0.0, -2.43425e-05, 6.01483e-06, -2.27454e-07, 3.9478e-09, 0.0),
    12: (-1.82624, 0.000260376, -4.56076e-05, 9.52057e-06, -9.05434e-07, 3.09544e-08),
    17: (0.0, -0.00162015, 0.000154323, -1.95751e-05, 5.52127e-07, 0.0),
    18: (0.0, -0.000203161, 0.000238466, -1.88715e-05, 3.68843e-07, 0.0),
    21: (0.0, -0.00222757, 0.000129905, -6.96293e-06, 9.10363e-08, 0.0),
    22: (0.0, -0.00250313, 0.000146871, -8.053e-06, 1.36781e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (27.0641, 0.3, 1.92286),  # 1
        (10.8198, 1.951, None),
        (0.0, 8.599, 1.84666),
        (0.0, 0.3, None),
        (10.9149, 2.6355, 1.58332),  # 5
        (-17.8819, d6, None),
        (-26.1204, 0.3, 1.91082),
        (8.6574, 0.9583, None),
        (-18.1884, 0.3, 1.72),
        (8.8924, 1.0217, 1.94595),  # 10
        (54.2438, d11, None),
        (8.0228, 1.2, 1.5441),
        (49.7917, 0.7, None),
        (0.0, d14, None),
        (5.8021, 2.9726, 1.497),  # 15
        (-19.7969, 0.6255, None),
        (15.6567, 0.5, 1.634),
        (8.7503, d18, None),
        (-18.2216, 0.4, 1.92286),
        (18.7996, 2.4255, None),  # 20
        (8.7716, 1.3961, 1.5441),
        (39.0194, 3.8501, None),
        (0.0, 0.9, 1.5168),
        (0.0, d24, None),  # 24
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
lens = build(table, epd=epd, angle=33.958)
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
