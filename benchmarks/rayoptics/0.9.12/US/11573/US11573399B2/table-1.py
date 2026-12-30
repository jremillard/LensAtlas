"""Miniature camera lens, 3 elements, 1.751 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.723554

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-22.34, 0.3004, -3.1452, 21.153, -146.23, 649.49, -1602.6, 1619.8, 0.0, 0.0),
    3: (14.656, -0.19037, -7.3486, 117.77, -1066.3, 5881.7, -19989.0, 32547.0, 0.0, 0.0),
    5: (-1.2769, -2.8279, 50.599, -908.17, 10398.0, -77977.0, 380830.0, -1134400.0, 1842500.0, -1240400.0),
    6: (-10.094, -7.9762, 90.252, -892.93, 6182.2, -28427.0, 83580.0, -147330.0, 139300.0, -53383.0),
    7: (-6.0898, -0.13695, -3.1551, 12.645, -26.083, 33.43, -27.349, 13.885, -3.9882, 0.49544),
    8: (-2.0213, -0.85511, 0.50741, 1.2697, -3.7611, 4.7684, -3.5119, 1.5478, -0.37947, 0.039889),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.34, None),  # 1
    (1.738, 0.326, 1.5444),
    (-6.194, 0.014, None),
    (0.0, 0.398, None),  # 4: stop
    (-0.909, 0.276, 1.5444),  # 5
    (-2.567, 0.149, None),
    (0.464, 0.365, 1.5444),
    (0.672, 0.95, None),  # 8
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
lens = build(ROWS, angle=44.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
