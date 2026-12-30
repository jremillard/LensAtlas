"""Zoom lens, 5 elements, 0.66 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.033  # no value depends on it
DISTANCE = 404.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.9088, 0.65119, -0.66737, 0.4954, -0.26323, 0.097613, -0.024518, 0.0039658, -0.00037181, 1.5307e-05),
    2: (0.0652, 0.37792, -1.0715, 10.595, -40.376, 83.612, -103.25, 74.636, -29.003, 4.6731),
    3: (0.2043, -0.34732, 0.95981, -2.3267, 1.5388, 6.0047, -19.583, 25.218, -15.351, 3.6366),
    4: (3.198, -0.28703, 1.2621, -5.6391, 17.33, -34.437, 42.572, -29.773, 9.0726, -0.11113),
    5: (22.1647, -0.28377, -1.098, 85.469, -1028.3, 7288.9, -33342.0, 96915.0, -163210.0, 122370.0),
    6: (43.1719, -1.9037, 12.426, 263.23, -8714.7, 137430.0, -1317400.0, 7648500.0, -24591000.0, 33618000.0),
    7: (-22.5293, -2.0625, 47.769, -1665.3, 41939.0, -671080.0, 6737500.0, -41170000.0, 139930000.0, -202760000.0),
    8: (-0.7248, -1.9212, 11.805, -77.689, 342.86, 800.76, -22161.0, 126800.0, -321830.0, 313900.0),
    9: (11.7497, -0.98031, 8.3824, -64.655, 419.16, -1768.8, 4680.1, -7580.6, 6902.0, -2712.0),
    10: (-0.1409, 0.33109, 0.0046224, 8.5742, -60.407, 310.29, -1038.2, 2277.4, -2833.1, 1472.4),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.3988, 0.24, 1.55),  # 1
    (1.294, 0.7569, None),
    (1.8212, 0.7934, 1.67),
    (-4.9885, 0.2702, None),
    (-2.7908, 0.2627, 1.55),  # 5
    (-2.9609, 0.1, None),
    (1.3141, 0.2407, 1.67),
    (1.2299, 0.1588, None),
    (2.8197, 0.5526, 1.54),
    (-0.7253, 0.2887, None),  # 10
    (0.0, 0.2121, 1.52),
    (0.0, 0.6226, None),  # 12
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
