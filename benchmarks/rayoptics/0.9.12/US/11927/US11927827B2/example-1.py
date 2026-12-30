"""Miniature camera lens, 5 elements, 8.11 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.37477

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.2264326, -0.01138967, 0.04710091, -0.09399819, 0.1172622, -0.09362472, 0.04763048, -0.01493843, 0.002632889, -0.0002007209),
    3: (0.01548297, -0.05943091, 0.2130992, -0.3822886, 0.4224537, -0.3010684, 0.138622, -0.03998518, 0.006587571, -0.0004744678),
    4: (0.7543238, -0.08293443, 0.1640816, -0.1494988, -0.08653903, 0.3902929, -0.4401323, 0.248767, -0.07220086, 0.008602467),
    5: (-0.723153, -0.04041004, 0.1581639, -0.3322999, 0.7381323, -1.009058, 0.8447449, -0.2919897, -0.07970703, 0.06864608),
    6: (-11.41201, 0.1481442, -0.5981454, 2.879886, -8.247626, 14.94147, -17.22685, 12.27315, -4.938038, 0.8612866),
    7: (9.877481, 0.1318366, 0.01234442, 0.006839746, -0.07328314, 0.1317707, -0.1240035, 0.05364793, -0.00855001, 0.003225761),
    8: (-10.0, -0.1150519, 0.08464915, -0.05450376, 0.03118906, -0.0156971, 0.005947474, -0.001445605, 0.0001940264, -1.080526e-05),
    9: (0.5385719, -0.1405279, 0.04952439, 0.001861292, -0.01411069, 0.007606838, -0.002191016, 0.0003916112, -4.22172e-05, 2.100217e-06),
    10: (7.911292, 0.006342125, -0.06438674, 0.06523173, -0.03326206, 0.009764386, -0.001685124, 0.0001642624, -7.902495e-06, 1.229188e-07),
    11: (0.7484142, 0.01252602, -0.03287659, 0.02252685, -0.007897519, 0.001543629, -0.0001609832, 7.647268e-06, -8.265741e-08, -1.457658e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8181, None),  # 1
    (1.9042, 1.1907, 1.535),
    (1451.482, 0.0808, None),
    (3.1488, 0.3917, 1.671),
    (1.9628, 0.4859, None),  # 5
    (-3.5738, 0.4145, 1.614),
    (-36.175, 2.0247, None),
    (13.2463, 0.34, 1.535),
    (3.0044, 0.3755, None),
    (55.0469, 0.8747, 1.671),  # 10
    (-4.7795, 0.7099, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.1012, None),  # 13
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
lens = build(ROWS, angle=17.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
