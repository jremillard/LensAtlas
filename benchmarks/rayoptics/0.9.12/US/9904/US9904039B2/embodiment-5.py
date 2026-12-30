"""Near-infrared lens, 4 elements, 5.098 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.27813, -0.00190187, -0.00492307, 0.000661652, 0.000386792, -3.62263e-05),
    2: (0.0, 0.00276139, 0.00205882, -0.000801541, -1.49895e-05, 0.00023776),
    3: (1.99587, 0.018241, 0.0030367, -0.00121116, -0.00178317, 0.000317281),
    4: (0.0, 0.00551339, 0.00192924, -0.00114931, -4.00069e-05, 0.00115572),
    6: (20.5658, -0.0517541, -0.0476376, -0.0207237, 0.0454269, -0.0404253),
    7: (-197.42, -0.0534501, -0.0244996, 0.00871643, -0.000717447, -0.000299506),
    8: (0.0, -0.0811005, -0.0183385, 0.0058868, 0.0033372, -0.00119705),
    9: (0.0, -0.0729852, 0.00569264, -0.000314163, 2.44243e-05, -1.40234e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.43554, 0.419, 1.5267),  # 1
    (3.95324, 0.151, None),
    (2.48878, 0.748, 1.5267),
    (13.67312, 0.109, None),
    (0.0, 1.295, None),  # 5
    (-5.07932, 0.685, 1.6178),
    (-9.10989, 0.343, None),
    (-10.0, 0.751, 1.5267),
    (4.37167, 0.1, None),
    (0.0, 0.21, 1.5098),  # 10
    (0.0, 0.589, None),  # 11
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
