"""Camera lens, 12 elements, 34 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 18.3784

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 1.12877e-05, 7.54278e-09, 3.77786e-11, -8.64032e-14, 2.2683e-16),
    15: (-1.0, -3.85799e-05, -9.55276e-08, 2.0221e-10, -5.21627e-12, 2.2387e-14),
    18: (0.0, 1.16752e-05, -2.00823e-08, 2.86154e-10, -7.78259e-13, 3.4805e-15),
    21: (0.0, 3.63716e-06, -5.43228e-09, 2.25434e-11, -7.54064e-14, 7.7846e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (348.4574, 2.4, 1.50412),  # 1
    (21.4609, 13.4044, None),
    (-105.0871, 4.5427, 1.92286),
    (-64.8044, 3.8789, None),
    (-34.8938, 2.0, 1.632947),  # 5
    (40.3703, 11.1155, 1.83481),
    (-48.0907, 0.2187, None),
    (31.3856, 7.6538, 1.83481),
    (-144.1208, 1.6, 1.657414),
    (31.7227, 5.4302, None),  # 10
    (28.8127, 5.341, 1.49782),
    (0.0, 1.2002, 1.713322),
    (55.401, 4.099, None),
    (0.0, 9.0459, None),
    (-46.5696, 1.8, 1.728267),  # 15
    (-592.3084, 0.2365, None),
    (51.5274, 10.3228, 1.49782),
    (-18.0668, 3.3432, None),
    (-48.0041, 1.4, 1.593929),
    (55.8143, 2.2498, None),  # 20
    (102.4799, 3.8639, 1.906998),
    (-1000.0, 17.2535, None),
    (0.0, 1.6, 1.5168),
    (0.0, 0.9835, None),  # 24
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
# From surface 22, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[21:-1])
lens = build(ROWS, angle=34.3817)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
