"""Camera lens, 14 elements, 51.6 mm, f/1.86. RayOptics 0.9.12.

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
EPD = 27.7419

ASPHERES = {  # surface: K, A4, A6
    7: (0.0, -1.1714e-06, 4.04242e-10),
    19: (0.0, 1.13379e-05, 1.62636e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-43.62202, 1.8, 1.95375),  # 1
    (62.41759, 5.0, 1.84666),
    (-281.93425, 0.654, None),
    (-167.37782, 5.5, 1.59319),
    (-40.10469, 0.476, None),  # 5
    (0.0, 0.0, None),
    (39.95627, 0.1, 1.56093),
    (41.35117, 6.0, 1.83481),
    (-308.32218, 0.2, None),
    (32.49687, 8.5, 1.49782),  # 10
    (-50.34522, 1.5, 1.58144),
    (20.84633, 5.4, None),
    (0.0, 11.043, None),
    (0.0, 3.1, None),
    (-19.87542, 1.1, 1.6727),  # 15
    (-102.49215, 0.2, None),
    (349.06334, 4.8, 1.755),
    (-33.68733, 0.1, 1.56093),
    (-30.204, 1.7, None),
    (-294.17915, 6.9, 1.49782),  # 20
    (-26.73936, 3.0, None),
    (-208.87897, 3.5, 2.00069),
    (-59.64897, 4.172, None),
    (-45.02223, 2.0, 1.62004),
    (-133.33333, 2.419, None),  # 25
    (-45.0, 2.0, 1.62004),
    (224.57692, 11.236, None),
    (0.0, 1.6, 1.5168),
    (0.0, 1.0, None),  # 29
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
# From surface 27, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[26:-1])
lens = build(ROWS, angle=23.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
