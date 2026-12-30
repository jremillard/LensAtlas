"""Camera lens, 13 elements, 51.6 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 27.8919

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.74106e-07, -3.40824e-10, 2.15394e-12, -1.54492e-15),
    16: (0.0, -1.95205e-07, 1.94342e-08, -8.61846e-11, -2.07763e-13),
    17: (0.0, 1.47643e-05, 2.08671e-08, 8.44852e-11, -6.9321e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-48.06457, 2.0, 1.6727),  # 1
    (50.03333, 2.861, 1.94595),
    (105.0, 2.805, None),
    (-226.31231, 6.827, 1.72916),
    (-47.98013, 0.644, None),  # 5
    (36.6491, 0.1, 1.56093),
    (36.85687, 5.622, 1.804),
    (217.9278, 0.2, None),
    (28.49361, 7.332, 1.59319),
    (-161.37986, 1.5, 1.64769),  # 10
    (20.99038, 5.164, None),
    (0.0, 10.32, None),
    (0.0, 2.7, None),
    (-23.41799, 1.1, 1.64769),
    (998.77224, 0.2, None),  # 15
    (85.12299, 5.0, 1.77377),
    (-35.29338, 2.485, None),
    (-73.80381, 6.4, 1.49782),
    (-23.23519, 6.356, None),
    (-177.7544, 2.927, 1.94595),  # 20
    (-63.69645, 1.9, 1.64769),
    (-482.01125, 2.887, None),
    (-50.20764, 1.9, 1.64769),
    (0.0, 10.5, None),
    (0.0, 1.6, 1.5168),  # 25
    (0.0, 1.0, None),  # 26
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[22:-1])
lens = build(ROWS, angle=22.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
