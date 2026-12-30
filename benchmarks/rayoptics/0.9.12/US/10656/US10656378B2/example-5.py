"""Wide-angle lens, 5 elements, 0.94 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.156494, -0.1148954, 0.0349747, -0.005667772, 0.0004824406, -1.698716e-05),
    4: (-0.08459917, 0.3424019, -0.1653788, -0.008983209, 0.01413531, -0.001918759, 0.0),
    5: (0.0, 0.1402155, -0.09368663, 0.1125311, -0.07114236, 0.01925347, -0.001834013),
    6: (0.0, 0.05683552, 0.02922295, -0.02340495, 0.01540024, 0.0, 0.0),
    10: (53.2, -0.08278411, -0.07165862, 0.03903469, -0.03898372, 0.0, 0.0),
    11: (0.0, -0.03558933, -0.04555847, 0.01729529, -0.004937456, 0.0007998377, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.0986, 1.0, 1.744),  # 1
    (2.9092, 2.7939, None),
    (28.0, 0.53, 1.535),
    (1.8, 0.589, None),
    (7.7274, 2.0078, 1.661),  # 5
    (0.0, 1.0568, None),
    (0.0, 0.2599, None),
    (2.1954, 1.897, 1.55),
    (-1.7899, 0.05, None),
    (13.9835, 0.5955, 1.661),  # 10
    (8.4965, 0.3303, None),
    (0.0, 0.61, 1.517),
    (0.0, 1.2509, None),  # 13
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
