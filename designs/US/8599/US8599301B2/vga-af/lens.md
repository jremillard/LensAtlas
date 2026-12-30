# Camera lens with a liquid-like focusing layer, 1.5 mm, f/1.3

- lens: US8599301B2/vga-af
- source: US8599301B2
- example: System VGA_AF, tables 12 to 14 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
- f_number: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera made on the wafer, thousands at a time: thin layers of two clear materials (index 1.37 and
1.62) are molded on top of each other, straight on the detector. A soft layer on a glass plate in
front changes its curvature with temperature and focuses the camera; seven molded layers follow.
From the patent "Arrayed imaging systems having improved alignment and associated methods".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent counts the object as surface 1, so its surface numbers are one higher.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.88.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | 1.43 / 60 | element 1, asphere |
| 2 | infinity | 0.2 | 1.526 / 62.545 | cemented, element 2 |
| 3 | infinity | 0.05 | air |  |
| 4 | 0.8414661 | 0.3366751 | 1.37 / 92 | stop, element 3, asphere |
| 5 | 0.7257141 | 0.4340219 | 1.62 / 32 | cemented, element 4, asphere |
| 6 | 0.6002909 | 0.2037323 | 1.37 / 92 | cemented, element 5, asphere |
| 7 | 1.128762 | 0.3617095 | 1.62 / 32 | cemented, element 6, asphere |
| 8 | 1.872443 | 0.65 | 1.37 / 92 | cemented, element 7, asphere |
| 9 | -6.776813 | 0.03803262 | 1.62 / 32 | cemented, element 8, asphere |
| 10 | 2.223674 | 0.2159973 | 1.37 / 92 | cemented, element 9, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4E-02 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 2.153E-01 | -4.558E-01 | 5.998E-01 | 1.651E-02 |
| 5 | 0 | 0 | -1.302E+00 | 3.804E-01 | 2.71E-01 | -3.341E+00 |
| 6 | 0 | 3.325E-01 | -2.274E+00 | -5.859E+00 | 2.55E+01 | -5.031E+01 |
| 7 | 0 | 7.246E-01 | -5.474E-01 | -1.793E+00 | 6.142E-01 | -7.088E+01 |
| 8 | 0 | 0 | 1.017E+00 | 9.634E+00 | -6.233E+01 | 8.179E+01 |
| 9 | 0 | 0 | -1.169E+01 | 5.616E+01 | -1.15E+02 | 8.575E+01 |
| 10 | 0 | 6.961E-01 | -2.4E+00 | 5.905E-01 | 6.77E+00 | -7.627E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the focus from the last surface | object at infinity | 0.2159973 | mm | 0.029 | printed | System VGA_AF, tables 12 to 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last material touches the detector, so the image lies inside index 1.37. The focal length here
  is the one in air (1 divided by the power). The detector interface behind the image, 1.458 /
  67.82, is left out.
- The printed focal length, 1.5 mm, is a round value: the table gives 1.598 mm. The picture is sharp
  at the printed distance, so the table is right.
- Beams from the middle of the picture to 0.7 of the field meet within 0.0026 mm (rms), with 70
  percent of the aperture. Rays at the rim of the aperture run off toward the corners of the
  picture, where the steep surfaces cut the beam.
- The first layer changes for near objects (table 13): thickness 0.0619 and A2 = 0.0429 for an
  object at 400 mm; thickness 0.063 and A2 = 0.0493 at 100 mm. The table here holds the setting for
  infinity. Traced with those values, both near objects stay sharp on the axis (0.003 and 0.004 mm
  rms).
- The table was read by an AI from the text of the patent and traced before it was taken.
