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
EPD = 3.37555

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.1948727, 0.001669056, 0.004917442, -0.01420004, 0.02316117, -0.02246843, 0.01323657, -0.004663353, 0.0009054558, -7.543825e-05),
    3: (0.01274648, -0.06392608, 0.1521925, -0.1847388, 0.1313067, -0.04740108, 0.0003945578, 0.006408997, -0.002197177, 0.0002442517),
    4: (-0.3162982, -0.1149729, 0.100591, 0.1689105, -0.6453472, 0.9787108, -0.8439413, 0.4261025, -0.117655, 0.01380501),
    5: (-1.327622, -0.05765535, 0.03044281, 0.4347724, -1.416366, 2.75764, -3.378854, 2.620044, -1.18938, 0.2425262),
    6: (-7.627307, 0.09362114, -0.2981006, 1.712801, -5.522374, 11.06112, -13.92846, 10.72072, -4.611406, 0.8498238),
    7: (9.878465, 0.1373227, -0.1534121, 0.7605775, -2.029448, 3.270412, -3.248621, 1.916202, -0.6048751, 0.07894907),
    8: (-9.998771, -0.06114351, 0.03581298, -0.03236442, 0.03311733, -0.02232281, 0.008940946, -0.002075222, 0.0002580235, -1.326716e-05),
    9: (-0.2278221, -0.07583022, 0.03445127, -0.0371703, 0.03454092, -0.01889444, 0.005968675, -0.001079474, 0.0001035829, -4.071026e-06),
    10: (7.907961, -0.0223674, 0.02512887, -0.04377586, 0.03795814, -0.01828933, 0.00516924, -0.0008520552, 7.586242e-05, -2.82039e-06),
    11: (0.7718785, -0.01643883, 0.01271762, -0.01057126, 0.005190024, -0.001368957, 0.0001561833, 4.405767e-06, -2.580998e-06, 1.627237e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8467, None),  # 1
    (1.9032, 1.2201, 1.535),
    (128.52, 0.0814, None),
    (2.6678, 0.3, 1.671),
    (1.8405, 0.5149, None),  # 5
    (-3.3745, 0.4948, 1.614),
    (-22.5209, 2.0585, None),
    (-13.9818, 0.34, 1.535),
    (5.1344, 0.2838, None),
    (0.0, 0.885, 1.671),  # 10
    (-4.6059, 0.4272, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.3838, None),  # 13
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
