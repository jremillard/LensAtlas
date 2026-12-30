"""Miniature camera lens, 5 elements, 7.51 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.7556243, -0.03253018, 0.2027692, -0.4514679, 0.6088359, -0.5174769, 0.2804357, -0.09398112, 0.01774726, -0.001441669),
    3: (-43.20273, -0.003207601, 0.2020017, -0.7354814, 1.379609, -1.524426, 1.035218, -0.4259982, 0.09767885, -0.009590552),
    4: (26.70444, -0.08333016, 0.6125861, -2.695444, 6.772049, -10.15622, 9.374839, -5.245898, 1.63567, -0.2184406),
    5: (-6.176005, -0.2642009, 4.223481, -26.84801, 103.1412, -247.5674, 376.8386, -353.7039, 186.8067, -42.46874),
    6: (-89.37349, 0.1544996, -0.0656589, -0.7868921, 5.998122, -18.21531, 30.26191, -28.90805, 14.93796, -3.246177),
    7: (12.66477, 0.2353277, -0.9269028, 4.740977, -14.6531, 27.98015, -33.45896, 24.20978, -9.548502, 1.550208),
    8: (-36.73856, -0.04109771, 0.05295352, -0.1153473, 0.1621278, -0.1279876, 0.05878045, -0.01565687, 0.002252312, -0.0001358966),
    9: (-0.03996299, -0.2713096, 0.7320515, -1.01234, 0.8062977, -0.3858731, 0.1120035, -0.01909788, 0.001736989, -6.392981e-05),
    10: (-2.474461, -0.4490529, 1.12028, -1.432512, 1.069894, -0.4895669, 0.139041, -0.02386868, 0.002265323, -9.120142e-05),
    11: (1.800493, -0.1041283, 0.1797162, -0.1462349, 0.06664439, -0.01832797, 0.00330167, -0.0004454551, 4.683269e-05, -2.640791e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8101, None),  # 1
    (1.7476, 1.15, 1.544),
    (-12.7748, 0.2221, None),
    (7.1619, 0.3705, 1.671),
    (1.9924, 0.4552, None),  # 5
    (-106.7772, 0.3465, 1.544),
    (3.9341, 1.9441, None),
    (-4.6956, 0.6416, 1.671),
    (-2.7824, 0.0501, None),
    (-2.6891, 0.39, 1.544),  # 10
    (-4.5839, 0.1294, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.5895, None),  # 13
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
