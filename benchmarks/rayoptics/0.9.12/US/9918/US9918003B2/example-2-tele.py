"""Camera lens, 6 elements, 15 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.20833

ASPHERES = {  # surface: K, A4, A6
    1: (-81.9456, -0.000531853, -7.42778e-06),
    2: (-90.0, 9.14133e-05, 1.43749e-05),
    3: (-10.8476, 0.00116459, -1.83197e-05),
    4: (0.972251, 0.000135326, 7.8117e-06),
    6: (-63.9115, 0.00215637, 1.053e-05),
    7: (-90.0, 0.00480467, 7.24665e-05),
    8: (-10.2518, 0.00660769, 0.000161089),
    9: (1.25753, -2.95145e-05, 0.000376702),
    10: (-1.25455, -0.00116553, 2.81324e-05),
    11: (-4.99122, 0.00163656, -0.000160913),
    12: (-0.581002, -0.00388415, 0.000165437),
    13: (1.22656, -0.00486561, 0.000116617),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (33.245, 1.3, 1.72916),  # 1
    (144.445, 1.95, None),
    (12.849, 1.4, 1.5924),
    (-9.797, 0.97, None),
    (0.0, 0.2, None),  # 5
    (-13.239, 0.8, 1.80518),
    (60.932, 0.2, None),
    (5.788, 1.2, 1.64),
    (4.534, 1.35, None),
    (5.805, 1.8, 1.5924),  # 10
    (4.659, 1.28, None),
    (5.752, 1.0, 1.84666),
    (6.534, 4.54377, None),  # 13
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
lens = build(ROWS, angle=14.48)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
